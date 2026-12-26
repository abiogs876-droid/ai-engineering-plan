import datetime
import requests
import urllib3

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

# --- KONFIGURATION ---
SAP_HOST = "https://vhaetws1wd01.sap.alahly.com:44300"
SERVICE = "FAC_CURRENCY_EXCHANGE_RATE_SRV"
ENTITY_SET = "C_CurrencyExchangeRate"
CLIENT = "110"
USER = "m.abio"
PASSWORD = input("SAP Passwort: ").strip()

BASE_URL = f"{SAP_HOST}/sap/opu/odata/sap/{SERVICE}"

# Ziel-Datum: 30.12.2025 -> OData-Timestamp in Millisekunden (UTC)
target_date = datetime.datetime(2025, 12, 30, 0, 0, 0, tzinfo=datetime.timezone.utc)
odata_date = f"/Date({int(target_date.timestamp() * 1000)})/"

session = requests.Session()
session.auth = (USER, PASSWORD)
session.headers.update({"Accept": "application/json"})

# --- SCHRITT 1: CSRF-Token holen ---
print("\n1) Hole X-CSRF-Token von SAP...")
token_resp = session.get(
    f"{BASE_URL}/",
    params={"sap-client": CLIENT},
    headers={"X-CSRF-Token": "Fetch"},
    verify=False,
    timeout=60,
)
token_resp.raise_for_status()
csrf_token = token_resp.headers.get("X-CSRF-Token")
print(f"   Token erhalten: {csrf_token}")

headers = {
    "X-CSRF-Token": csrf_token,
    "Content-Type": "application/json",
}

# --- SCHRITT 2: Draft mit allen Muss- und Kursfeldern anlegen ---
payload = {
    "ExchangeRateTypeForEdit": "M",
    "SourceCurrencyForEdit": "USD",
    "TargetCurrencyForEdit": "EGP",
    "ExchangeRateEffectiveDateFoEd": odata_date,
    "ExchangeRate": "60.00000",
    "AbsoluteExchangeRate": "60.00000",
    "DirectQuotedEffectiveExchRate": "60.00000",
    "NumberOfSourceCurrencyUnits": "1",
    "NumberOfTargetCurrencyUnits": "1",
    "ExchRateIsIndirectQuotation": "D",
}

print("\n2) Lege Draft per POST an (M | USD -> EGP | 30.12.2025 | 60.00000)...")
draft_resp = session.post(
    f"{BASE_URL}/{ENTITY_SET}",
    params={"sap-client": CLIENT},
    headers=headers,
    json=payload,
    verify=False,
    timeout=60,
)

print(f"   Draft-Statuscode: {draft_resp.status_code}")
if draft_resp.status_code not in (200, 201):
    print("Fehler beim Draft-Anlegen:")
    print(draft_resp.text[:1000])
    raise SystemExit()

draft_data = draft_resp.json()["d"]
draft_uuid = draft_data["DraftUUID"]
exch_type = draft_data.get("ExchangeRateType", "")
src_curr = draft_data.get("SourceCurrency", "")
tgt_curr = draft_data.get("TargetCurrency", "")
eff_date = draft_data.get("ExchangeRateEffectiveDate", "")

print(f"   Draft erstellt! DraftUUID = {draft_uuid}")
print(f"   Keys vom Draft: Type='{exch_type}', Source='{src_curr}', Target='{tgt_curr}', Date='{eff_date}'")

# --- SCHRITT 3: Draft aktivieren ---
print("\n3) Aktiviere Draft...")
activate_params = {
    "sap-client": CLIENT,
    "ExchangeRateType": f"'{exch_type}'",
    "SourceCurrency": f"'{src_curr}'",
    "TargetCurrency": f"'{tgt_curr}'",
    "ExchangeRateEffectiveDate": f"'{eff_date}'",
    "DraftUUID": f"guid'{draft_uuid}'",
    "IsActiveEntity": "false",
}

act_resp = session.post(
    f"{BASE_URL}/C_CurrencyExchangeRateActivation",
    params=activate_params,
    headers={"X-CSRF-Token": csrf_token},
    verify=False,
    timeout=60,
)

print(f"   Aktivierungs-Statuscode: {act_resp.status_code}")
if act_resp.status_code in (200, 201, 204):
    print("ERFOLG! Der Wechselkurs 30.12.2025 = 60.00000 ist jetzt aktiv in OB08!")
else:
    print("Fehler bei der Aktivierung:")
    print(act_resp.text[:1000])
