

print("das ist einen projekt für Wechsel kursrechner von EGP zu USD") 
try: 
    egp_amount = float(input("bitt gib mir den Betrag in EG ein"))
    excange_rate = float(input("bitte gib mir den Wechselkurs von EGP zu USD ein"))

    if egp_amount < 0 or excange_rate <=0: 
        print ("bitte geben Sie einen positiven Betrag und Wechselkurs ein")
    else : 
        use_amount = egp_amount / excange_rate 
        print (f"{egp_amount:.2f} egp entsprechen {use_amount:.2f} usd")
except ValueError:
    print ("es tut mir leid aber es gib einen Fehler und ich weis es nicht was ist den Fehler")
     print ("es tut mir leid aber es gib einen Fehler und ich weis es nicht was ist den Fehler")

    



