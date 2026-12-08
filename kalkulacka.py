znamienko = ""
znamienka = {"+", "-", "*", "/"}
vysledok = 0
riadok = ""

while riadok.lower() != "n":
    riadok = input("Zadajte priklad (A + alebo - alebo / alebo * B (n pre exit): ")
    if len(riadok.split()) == 3:
        a, znamienko, b = riadok.split()  
        try:
            a = float(a)
            b = float(b)
        except ValueError:
            print("SYNTAX ERROR")
            continue
        if znamienko in znamienka:
            if znamienko == "+":
                vysledok = a + b
                print(vysledok)
            if znamienko == "-":
                vysledok = a - b
                print(vysledok)
            if znamienko == "*":
                vysledok = a * b
                print(vysledok)
            if znamienko == "/":
                if b != 0:
                    vysledok = a / b
                    print(vysledok)
                else:
                    print("SYNTAX ERROR")
        else:
            print("SYNTAX ERROR")
    elif riadok.lower() != "n":
        print("SYNTAX ERROR")