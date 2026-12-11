import random
import webbrowser


def High_Lower():
    pocet_pokusov = 0
    max_pokusov = 5
    cislo = random.randint(1, 20)
    print("\n=== HIGH LOWER ===")
    print("Hádaš číslo od 1 do 20. PC ti povie, či viac alebo menej.")

    while pocet_pokusov < max_pokusov:
        try:
            tip = int(input(f"Zadaj svoj tip ({pocet_pokusov + 1}/{max_pokusov}): "))
        except ValueError:
            print("Neplatný tip, zadaj celé číslo.")
            continue

        pocet_pokusov += 1

        if tip > cislo:
            print("Menej")
        elif tip < cislo:
            print("Viac")
        else:
            print("Uhádol si! Končím.")
            return

    print(f"Minul si všetkých {max_pokusov} pokusov. Myslel som si číslo {cislo}.")


def kamen():
    moje_body = 0
    pc_body = 0
    zoznam = ["kameň", "papier", "nožnice"]

    while pc_body < 3 and moje_body < 3:
        pc = random.choice(zoznam)
        print("\n=== KAMEŇ PAPIER NOŽNICE ===")
        tip_KPN = input("Zadaj tip (kameň, papier, nožnice): ").lower().strip()

        if tip_KPN not in zoznam:
            print("Neplatný tip")
            continue

        print(f"Počítač zvolil: {pc}")

        if tip_KPN == pc:
            print("Remíza!")
        elif (
            (tip_KPN == "kameň" and pc == "nožnice")
            or (tip_KPN == "papier" and pc == "kameň")
            or (tip_KPN == "nožnice" and pc == "papier")
        ):
            print("Vyhral si!")
            moje_body += 1
        else:
            print("Prehral si!")
            pc_body += 1

        print(f"Stav je ty {moje_body} : {pc_body} pc")

    print("\n=== VÝSLEDKY ===")
    if moje_body > pc_body:
        print("Vyhral si")
    elif moje_body < pc_body:
        print("Prehral si")
    else:
        print("Remíza")

    print(f"Konečný stav je: ty {moje_body} : {pc_body} pc")


def kocka():
    body_clovek = 0
    body_pc = 0

    for i in range(1, 6):
        print(f"\n--- {i}. KOLO ---")
        input("Pre hod kockou stlač Enter...")

        hod_clovek = random.randint(1, 6)
        hod_pc = random.randint(1, 6)

        print(f"Tvoj hod: {hod_clovek}")
        print(f"PC hod: {hod_pc}")

        if hod_clovek > hod_pc:
            print("Vyhral si")
            body_clovek += 1
        elif hod_clovek < hod_pc:
            print("Prehral si")
            body_pc += 1
        else:
            print("Remíza")
            body_clovek += 1
            body_pc += 1

        print(f"Stav je ty {body_clovek} : {body_pc} pc")

    print("\n--- VÝSLEDOK ---")
    print(f"Tvoje body spolu: {body_clovek} | PC body spolu: {body_pc}")

    if body_clovek > body_pc:
        print("Vyhral si!")
    elif body_clovek < body_pc:
        print("Vyhral počítač!")
    else:
        print("Remíza!")


def suboj_bojovnikov():
    hp_hrac = 100
    hp_pc = 100

    print("\n=== SÚBOJ BOJOVNÍKOV ===")

    while hp_hrac > 0 and hp_pc > 0:
        print(f"\nTvoje HP: {hp_hrac} | PC HP: {hp_pc}")
        print("1 - Rýchly útok (10-15 dmg)")
        print("2 - Silný útok (25-35 dmg, 50% šanca)")
        print("3 - Liečenie (+15-20 HP)")

        akcia = input("Tvoj ťah: ").strip()

        if akcia == "1":
            dmg = random.randint(10, 15)
            hp_pc -= dmg
            print(f"Zasiahol si počítač za {dmg} HP!")
        elif akcia == "2":
            if random.randint(1, 2) == 1:
                dmg = random.randint(25, 35)
                hp_pc -= dmg
                print(f"KRITICKÝ ZÁSAH! Dal si {dmg} HP!")
            else:
                print("Minul si! Silný útok nevyšiel.")
        elif akcia == "3":
            heal = random.randint(15, 20)
            hp_hrac += heal
            print(f"Vyliečil si sa o {heal} HP.")
        else:
            print("Neplatný príkaz, stratil si ťah!")

        if hp_pc <= 0:
            break

        pc_akcia = random.randint(1, 3)
        if pc_akcia == 1:
            dmg = random.randint(10, 15)
            hp_hrac -= dmg
            print(f"PC použil rýchly útok a zobral ti {dmg} HP.")
        elif pc_akcia == 2:
            if random.randint(1, 2) == 1:
                dmg = random.randint(25, 35)
                hp_hrac -= dmg
                print(f"PC trafil silný útok za {dmg} HP!")
            else:
                print("PC skúsil silný útok, ale minul!")
        else:
            heal = random.randint(15, 20)
            hp_pc += heal
            print(f"PC sa vyliečil o {heal} HP.")

    print("\n--- KONIEC SÚBOJA ---")
    if hp_hrac > 0:
        print("Vyhral si! Porazil si počítač.")
    else:
        print("Prehral si! Došli ti životy.")


def obesenec():
    zoznam_obesenec = [
        "klavesnica", "mys", "pizza", "mravec", "mexico", "oblak",
        "zaves", "slon", "auto", "formula", "pohar", "kofola",
        "kino", "parlament", "veda", "technika", "revolúcia", "vojna"
    ]
    slovo = random.choice(zoznam_obesenec)

    uhadnute = []
    zivoty = 6

    while zivoty > 0:
        stav = ""
        for pismeno in slovo:
            if pismeno in uhadnute:
                stav += pismeno + " "
            else:
                stav += "_ "

        print(f"\nSlovo: {stav}")
        print(f"Zostávajúce životy: {zivoty}")

        if "_" not in stav:
            print("Gratulujem, uhádol si celé slovo!")
            break

        tip_obesenec = input("Zadaj písmeno: ").lower().strip()

        if len(tip_obesenec) != 1:
            print("Zadaj prosím práve jedno písmeno.")
            continue

        if tip_obesenec in uhadnute:
            print("Toto písmeno si už skúšal!")
        elif tip_obesenec in slovo:
            print("Správne!")
            uhadnute.append(tip_obesenec)
        else:
            print("Vedľa! Toto písmeno tam nie je.")
            uhadnute.append(tip_obesenec)
            zivoty -= 1

    if zivoty == 0:
        print(f"\nPrehral si! Hľadané slovo bolo: {slovo}")


def sipky():
    body = 301
    pocet_hodov = 0

    while body > 0:
        try:
            hod = int(input("Zadaj hodnotu hodu: "))
        except ValueError:
            print("Zadaj celé číslo.")
            continue

        if hod < 0:
            print("Hod nemôže byť záporný.")
        elif hod <= body:
            body -= hod
            pocet_hodov += 1
        else:
            print("Prekročené skóre")
        print(f"Tvoje body: {body}")

    print(f"Tvoj počet hodov je {pocet_hodov}")


def provizia():
    suma = float(input("Za akú sumu sa predala nehnuteľnosť? "))
    provizia_pct = float(input("Aká je tvoja provízia v %? "))

    print("Tvoja provízia je", suma * provizia_pct / 100)
    input("Stlač Enter pre pokračovanie...")


def aquapark():
    vek = float(input("Koľko máš rokov? "))
    cas = float(input("Koľko hodín plánuješ byť v bazéne? "))

    if vek <= 6:
        cena = 0
    elif vek <= 15:
        cena = 2.50 * cas
    elif vek <= 65:
        cena = 4.00 * cas
    else:
        cena = 3.00 * cas

    print("Cena pred zľavou:", cena, "€")

    if cas > 3:
        cena = cena * 0.9
        print("Dostal si zľavu 10 %!")
    else:
        print("Ak by si tam bol viac ako 3 hodiny, mal by si zľavu 10 %.")

    print("Konečná cena:", cena, "€\n")


def kalkulacka():
    cislo_1 = float(input("Zadaj prvé číslo: "))
    operacia = input("Zadaj operáciu (+, -, *, /): ").strip()
    cislo_2 = float(input("Zadaj druhé číslo: "))

    if operacia == "+":
        print(f"{cislo_1} + {cislo_2} = {cislo_1 + cislo_2}")
    elif operacia == "-":
        print(f"{cislo_1} - {cislo_2} = {cislo_1 - cislo_2}")
    elif operacia == "*":
        print(f"{cislo_1} * {cislo_2} = {cislo_1 * cislo_2}")
    elif operacia == "/":
        if cislo_2 == 0:
            print("Nulou sa nedá deliť.")
        else:
            print(f"{cislo_1} / {cislo_2} = {cislo_1 / cislo_2}")
    else:
        print("Neplatný údaj")

def stupne():
    while True:
        volba_stupne= input("a - C na F b- F na C c - koniec (a/b/c): ")
        hodnota = int(input("Zadaj hodnotu: "))
        if volba_stupne== "a":
            vysledok = hodnota * 1.8 + 32
            print(f"{hodnota} °C = {vysledok:.2f} °F")
        elif volba_stupne== "b":
            vysledok = (hodnota - 32) * 5 / 9
            print(f"{hodnota} °F = {vysledok:.2f} °C")
        elif volba_stupne== "c":
            print("Končím ")
            break
        else:
            print("Neplatná voľba.")

def vaha():
    while True:
        volba_vaha = input("a - kg na Lbs b - Lbs na kg c - koniec (a/b/c)")
        hodnota_vaha = int(input("Zadaj hodnotu: "))
        if volba_vaha == "a":
            vysledok_vaha = hodnota_vaha *2.2046
            print(f"{hodnota_vaha} kg = {vysledok_vaha:.2f} Lbs")
        elif volba_vaha == "b":
            vysledok_vaha = hodnota_vaha /2.2046
            print(f"{hodnota_vaha}Lbs = {vysledok_vaha:.2f} kg")
        elif volba_vaha == "c":
            print("Končím ")
            break
        else:
            print("Neplatná volba ")



def webopener():
    volba_web= input(
        "Zadaj 1 youtube, 2 google, 3 github, 4 twitch, "
        "5 spotify, 6 mail, 7 gemini: "
    ).strip().lower()

    if volba_web == "1":
        webbrowser.open("https://www.youtube.com")
    elif volba_web == "2":
        webbrowser.open("https://www.google.com")
    elif volba_web == "3":
        webbrowser.open("https://github.com")
    elif volba_web == "4":
        webbrowser.open("https://twitch.tv")
    elif volba_web == "5":
        webbrowser.open("https://open.spotify.com")
    elif volba_web == "6":
        webbrowser.open("https://mail.google.com")
    elif volba_web == "7":
        webbrowser.open("https://gemini.google.com")
    else:
        print("Neznáma voľba.")


def hlavne_menu():
    print("\n=== HLAVNE MENU ===")
    print("1. HRY")
    print("2. VÝPOČTY")
    print("0. KONIEC")


def menu_hry():
    print("\n=== MENU HRY ===")
    print("1. HIGH LOWER")
    print("2. KAMEN PAPIER NOZNICE")
    print("3. HOD KOCKOU")
    print("4. SUBOJ BOJOVNIKOV")
    print("5. SIPKY")
    print("6. OBESENEC")
    print("0. KONIEC")

def menu_vypocty():
    print("\n=== MENU VÝPOČTY ===")
    print("1. PROVÍZIA")
    print("2. VSTUP VÝPOČET")
    print("3. EZ KALKULAČKA")
    print("4. WEB OPENER")
    print("5. TEPLOTNY KONVENTER")
    print("6. VAHA KONVERTER")
    print("0. Späť do hlavného menu")


def hry():
    while True:
        menu_hry()
        vyber_hry = input("Zadaj akú hru chceš hrať (1-6, 0): ").strip()
        if vyber_hry == "1":
            High_Lower()
        elif vyber_hry == "2":
            kamen()
        elif vyber_hry == "3":
            kocka()
        elif vyber_hry == "4":
            suboj_bojovnikov()
        elif vyber_hry == "5":
            sipky()
        elif vyber_hry == "6":
            obesenec()
        elif vyber_hry == "0":
            print("Vraciam sa do hlavného menu...")
            break
        else:
            print("Neplatný výber, skús znova.")


def výpočty():
    while True:
        menu_vypocty()
        vyber_vypocty = input("Zadaj aký výpočet chceš (1-4, 0): ").strip()
        if vyber_vypocty == "1":
            provizia()
        elif vyber_vypocty == "2":
            aquapark()
        elif vyber_vypocty == "3":
            kalkulacka()
        elif vyber_vypocty == "4":
            webopener()
        elif vyber_vypocty == "5":
            stupne()
        elif vyber_vypocty == "6":
            vaha()
        elif vyber_vypocty == "0":
            print("Vraciam sa do hlavného menu...")
            break
        else:
            print("Neplatný výber, skús znova.")


while True:
    hlavne_menu()
    vyber_menu = input("Zadaj číslo (1, 2, 0): ").strip()
    if vyber_menu == "1":
        hry()
    elif vyber_menu == "2":
        výpočty()
    elif vyber_menu == "0":
        print("Končím program... dovidenia.")
        break
    else:
        print("Neplatný výber, skús znova.")
        
