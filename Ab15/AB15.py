vendors = {
    "10001": {"name": "Nile Steel GmbH", "city": "Cairo", "payment_terms": "Net 30" ,
             "Currency": "USD" },
    "10002": {"name": "Delta Logistics", "city": "Alexandria", "payment_terms": "Net 15" , "Currency": "USD" },
    "10003": {"name": "Pyramids IT Services", "city": "Giza", "payment_terms": "Net 60", "Currency": "USD"},
}


def lookup_vendor(vendor_id):
    return vendors.get(vendor_id)


def print_vendor_details(vendor_id, vendor_data):
    print(f"\n--- Lieferant {vendor_id} ---")
    print(f"Name:         {vendor_data['name']}")
    print(f"Stadt:        {vendor_data['city']}")
    print(f"Zahlungsziel: {vendor_data['payment_terms']}")
    print(f"Währung:      {vendor_data['Currency']}")


print("=== Vendor Lookup Tool ===")
print("Vorhandene Nummern:", ", ".join(vendors.keys()))

while True:
    user_input = input("\nVendor-Nummer eingeben (oder 'q' zum Beenden): ").strip()

    if user_input.lower() == "q":
        print("Programm beendet.")
        break

    result = lookup_vendor(user_input)

    if result:
        print_vendor_details(user_input, result)
    else:
        print(f"Fehler: Vendor '{user_input}' wurde nicht gefunden.")