
Game_over=True
air = 5000
susu= 100
kopi= 3000
uang= 0

quarter = 0.25
dime = 0.20
nickel= 0.05
penny= 0.02

espresso = 2.27
latte = 3.07
capucino = 2.94
while Game_over == True:
    pesanan=input("apa yang anda inginkan(espresso/latte/cappucino)")
    if pesanan == "off":
        Game_over = False
    elif pesanan== "report":
        print(f"Air: {air}ml")
        print(f"susu:{susu}ml")
        print(f"kopi:{kopi}ml")
        print( f"uang:{uang}$")
    elif pesanan == "espresso":
        if kopi >= 30 and air >= 100:
            quarter_inp = int(input("Mau masukin berapa coin quarter"))
            dime_inp = int(input("Mau masukin berapa coin dime"))
            nickel_inp = int(input("Mau masukin berapa coin nickel"))
            penny_inp = int(input("Mau masukin berapa coin penny"))

            total = quarter * quarter_inp + dime * dime_inp + nickel * nickel_inp + penny * penny_inp
            print(total)
            if total <= espresso:
                print("Uang anda tidak cukup!!!")
            elif total >= espresso:
                print("duit cukup,kopi dibuat")
                kopi -= 30
                air -= 100
                uang += espresso
                print("Kopimu sudah jadi ,Selamat menikmati")
                if total >= espresso:
                    kembalian = total - espresso
                    print(f"uangmu lebih ini kembalian nya {kembalian}")

        if kopi <= 30 :
            print("Persedian kopi habis")
        if air <= 100:
            print("Persedian air habis")


    elif pesanan == "latte":
        if kopi >= 30 and air >= 100 and susu >=20:

            quarter_inp = int(input("Mau masukin berapa coin quarter"))
            dime_inp = int(input("Mau masukin berapa coin dime"))
            nickel_inp = int(input("Mau masukin berapa coin nickel"))
            penny_inp = int(input("Mau masukin berapa coin penny"))

            total = quarter * quarter_inp + dime * dime_inp + nickel * nickel_inp + penny * penny_inp
            print(total)
            if total <= latte:
                print("Uang anda tidak cukup!!!")
            elif total >= latte:
                print("duit cukup,kopi dibuat")
                kopi -= 30
                air -= 100
                susu-= 20
                uang += latte
                print("Kopimu sudah jadi ,Selamat menikmati")
                if total >=latte:
                    kembalian = total -latte
                    print(f"uangmu lebih ini kembalian nya {kembalian}")

        if kopi <= 30 :
            print("Persedian kopi habis")
        if air <= 100:
            print("Persedian air habis")
        if susu <= 20:
            print("Persedian susu habis")

    elif pesanan == "cappucino":
        if kopi >= 70 and air >= 100 and susu >=10:

            quarter_inp = int(input("Mau masukin berapa coin quarter"))
            dime_inp = int(input("Mau masukin berapa coin dime"))
            nickel_inp = int(input("Mau masukin berapa coin nickel"))
            penny_inp = int(input("Mau masukin berapa coin penny"))

            total = quarter * quarter_inp + dime * dime_inp + nickel * nickel_inp + penny * penny_inp
            print(total)
            if total <= capucino:
                print("Uang anda tidak cukup!!!")
            elif total >= capucino:
                print("duit cukup,kopi dibuat")
                kopi -= 70
                air -= 100
                susu -=10
                uang += capucino
                print("Kopimu sudah jadi ,Selamat menikmati")
                if total >= capucino:
                    kembalian = total - capucino
                    print(f"uangmu lebih ini kembalian nya {kembalian}")

        if kopi <= 70 :
            print("Persedian kopi habis")
        if air <= 100:
            print("Persedian air habis")
        if susu <= 10:
            print("Persedian susu habis")

