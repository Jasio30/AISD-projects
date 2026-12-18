import random
import os
import subprocess


PROGRAM_CPP = "./sorter"








def stworz_tablice(typ, n):
    tablica = []
    if typ == "1": 
        for i in range(n):
            tablica.append(random.randint(1, n * 10))
    elif typ == "2": 
        for i in range(1, n + 1):
            tablica.append(i)
    elif typ == "3": 
        for i in range(n, 0, -1):
            tablica.append(i)
    elif typ == "4": 
        for i in range(n):
             tablica.append(5)
    elif typ == "5": 
        polowa = n // 2
        for i in range(1, polowa + 1):
            tablica.append(i)
        for i in range(n - polowa, 0, -1):
             tablica.append(i)
    return tablica

def nazwa_typu(typ):
    if typ == "1": return "Losowe"
    elif typ == "2": return "Rosnace"
    elif typ == "3": return "Malejace"
    elif typ == "4": return "Stale"
    elif typ == "5": return "A-ksztaltne"
    return "zla liczba"

def nazwa_algorytmu(wybor):
    if wybor == "1": return "InsertionSort"
    elif wybor == "2": return "ShellSort"
    elif wybor == "3": return "SelectionSort"
    elif wybor == "4": return "HeapSort"
    elif wybor == "5": return "QuickSortLewy"
    elif wybor == "6": return "QuickSortLosowy"
    return "zla liczba"

def menu():
    if not os.path.exists("wyniki"):
        os.makedirs("wyniki")

    while True:
        print("\n------------ MENU ------------")
        print("1. Wygeneruj dane")
        print("2. Uruchom konkretny algorytm")
        print("3. Uruchom wszystkie testy automatycznie")
        print("4. Wyczysc pliki i wyniki")
        print("5. Wyjdz")
        wybor = input("Co chcesz zrobic? (1-5): ")

        if wybor == "1":
            n = int(input("Podaj liczbe elementow n: "))
            print("Typy: \n1. Losowe \n2. Rosnace \n3. Malejace \n4. Stale \n5. A-ksztaltne")
            typ = input("Wybierz typ (1-5): ")
            
            dane = stworz_tablice(typ, n)
            

            plik = open("dane.txt", "w")
            for liczba in dane:
                plik.write(str(liczba) + "\n")
            plik.close()
            
            plik_meta = open("dane_meta.txt", "w")
            plik_meta.write(str(n) + "\n" + nazwa_typu(typ))
            plik_meta.close()
            
            print("Wygenerowano dane")

        elif wybor == "2":
            print("Algorytmy: \n1. Insertion \n2. Shell \n3. Selection \n4. Heap \n5. Quick(Lewy) \n6. Quick(Losowy)")
            algo = input("Wybierz algorytm (1-6): ")
            
            plik_meta = open("dane_meta.txt", "r")
            linie = plik_meta.readlines()
            plik_meta.close()
            n_str = linie[0].strip()
            typ_str = linie[1].strip()

            print("Sortowanie")
            wynik = subprocess.run([PROGRAM_CPP, algo], capture_output=True, text=True)
            czas = wynik.stdout.strip()
            print("Czas działania algorytmu", nazwa_algorytmu(algo), ":", czas, "ms")

            sciezka = "wyniki/" + nazwa_algorytmu(algo) + "-" + typ_str + "-" + n_str + ".txt"
            plik_wynik = open(sciezka, "w")
            plik_wynik.write(czas)
            plik_wynik.close()

        elif wybor == "3":
            rozmiary = [1000, 2000, 3000, 4000, 5000, 6000, 7000, 8000, 9000, 10000]
            algorytmy_id = ["1", "2", "3", "4", "5", "6"]
            typy_id = ["1", "2", "3", "4", "5"]

            print("Testy rozpoczete")
            for algo in algorytmy_id:
                for typ in typy_id:
                    for n in rozmiary:
                        dane = stworz_tablice(typ, n)
                        
                        plik = open("dane.txt", "w")
                        for liczba in dane:
                            plik.write(str(liczba) + "\n")
                        plik.close()

                        wynik = subprocess.run([PROGRAM_CPP, algo], capture_output=True, text=True)
                        czas = wynik.stdout.strip()

                        n_algo = nazwa_algorytmu(algo)
                        n_typu = nazwa_typu(typ)
                        print(f"Test: {n_algo}, {n_typu}, n={n} -> Czas: {czas} ms")

                        sciezka = "wyniki/" + n_algo + "-" + n_typu + "-" + str(n) + ".txt"
                        plik_wynik = open(sciezka, "w")
                        plik_wynik.write(czas)
                        plik_wynik.close()
            print("Koniec testów automatycznych")

        elif wybor == "4":
            print("Czyszczenie plików")
            

            if os.path.exists("dane.txt"): 
                os.remove("dane.txt")
            if os.path.exists("dane_meta.txt"): 
                os.remove("dane_meta.txt")
            if os.path.exists("posortowane.txt"): 
                os.remove("posortowane.txt")
            

            if os.path.exists("wyniki"):
                for plik in os.listdir("wyniki"):
                    os.remove("wyniki/" + plik)
                    

            if os.path.exists("wykresy_gotowe"):
                for plik in os.listdir("wykresy_gotowe"):
                    os.remove("wykresy_gotowe/" + plik)
                    
            print("Wyczyszczono dane, wyniki i wykresy")

        elif wybor == "5":
            break

if __name__ == "__main__":
    menu()