import os
import matplotlib.pyplot as plt

folder_wynikow = "wyniki"
folder_wykresow = "wykresy_gotowe"

if not os.path.exists(folder_wykresow):
    os.makedirs(folder_wykresow)

pliki = os.listdir(folder_wynikow)

dane = {}

for plik in pliki:

    nazwa_bez_txt = plik.replace(".txt", "")
    czesci = nazwa_bez_txt.split("-")
        
    if len(czesci) >= 3:    
        algorytm = czesci[0]
        n = int(czesci[-1])
        typ = "-".join(czesci[1:-1])
        
        f = open(folder_wynikow + "/" + plik, "r")
        czas = float(f.read().strip())
        f.close()
        
        if algorytm not in dane:
            dane[algorytm] = {}
                
        if typ not in dane[algorytm]:
            dane[algorytm][typ] = []
                
        dane[algorytm][typ].append((n, czas))


kolejnosc_typow = ["Losowe", "Rosnace", "Malejace", "Stale", "A-ksztaltne"]

for algorytm in dane:
    plt.figure(figsize=(10, 6))
    typy = dane[algorytm]
    
    for typ in kolejnosc_typow:
        if typ in typy:

            pomiary = typy[typ]

            pomiary.sort() 
            
            o_x = []
            o_y = []
            for p in pomiary:
                o_x.append(p[0])
                o_y.append(p[1])
            
            if typ == "Losowe": styl = "b-o"
            elif typ == "Rosnace": styl = "g-s"
            elif typ == "Malejace": styl = "r-^"
            elif typ == "Stale": styl = "c-d"
            elif typ == "A-ksztaltne": styl = "m-x"
            else: styl = "k.-"
            
            plt.plot(o_x, o_y, styl, label=typ)

    plt.title("Wykres dla " + algorytm)
    plt.xlabel("Liczba elementow n")
    plt.ylabel("Czas [ms]")
    plt.legend()
    plt.grid(True)
    

    nazwa_pliku = folder_wykresow + "/wykres_" + algorytm + ".png"
    plt.savefig(nazwa_pliku)
    plt.close()

print("Wykresy wygenerowane")