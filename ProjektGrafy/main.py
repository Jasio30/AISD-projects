import sys
import random
from grafy import GrafMacierzowy, GrafListowy, GrafKrawedziowy
from algorytmy import przeszukiwanie_wszerz_bfs, przeszukiwanie_w_glab_dfs, sortowanie_kahn, sortowanie_tarjan
from wizualizacja import rysuj_graf


def main():
    if len(sys.argv) < 2:
        print("Podaj --generate lub --user-provided")
        return

    tryb = sys.argv[1]
    liczba_wierzcholkow = 0
    wygenerowane_krawedzie = []

    if tryb == "--generate" or tryb == "-g":
        liczba_wierzcholkow = int(input("nodes> "))
        nasycenie = int(input("saturation> "))

        wszystkie_krawedzie = []
        for poczatek in range(1, liczba_wierzcholkow + 1):
            for koniec in range(poczatek + 1, liczba_wierzcholkow + 1):
                wszystkie_krawedzie.append((poczatek, koniec))

        ile_wybrac = int((nasycenie / 100.0) * len(wszystkie_krawedzie))
        wygenerowane_krawedzie = random.sample(wszystkie_krawedzie, ile_wybrac)

    elif tryb == "--user-provided" or tryb == "-u":
        liczba_wierzcholkow = int(input("nodes> "))

        for i in range(1, liczba_wierzcholkow + 1):
            wpisany_tekst = input("> ")
            if wpisany_tekst != "":
                pojedyncze_liczby = wpisany_tekst.split()
                for tekstowa_liczba in pojedyncze_liczby:
                    sasiad = int(tekstowa_liczba)
                    wygenerowane_krawedzie.append((i, sasiad))
    else:
        print("Bledny argument. Podaj --generate lub --user-provided")
        return

    reprezentacja = input("Wybierz reprezentacje (matrix, list, table)> ")

    if reprezentacja == "matrix":
        moj_graf = GrafMacierzowy(liczba_wierzcholkow)
    elif reprezentacja == "list":
        moj_graf = GrafListowy(liczba_wierzcholkow)
    elif reprezentacja == "table":
        moj_graf = GrafKrawedziowy(liczba_wierzcholkow)
    else:
        print("Brak takiej reprezentacji.")
        return

    for u, v in wygenerowane_krawedzie:
        moj_graf.dodaj_krawedz(u, v)

    while True:
        try:
            akcja = input("action> ")
            if akcja == "Print" or akcja == "print":
                moj_graf.wypisz_graf()
                
            elif akcja == "Breath-first search" or akcja == "bfs":
                print("BFS:", przeszukiwanie_wszerz_bfs(moj_graf))
                
            elif akcja == "Depth-first search" or akcja == "dfs":
                print("DFS:", przeszukiwanie_w_glab_dfs(moj_graf))
                
            elif akcja == "Kahn" or akcja == "kahn":
                try:
                    print("Wynik Kahna:", sortowanie_kahn(moj_graf))
                except Exception as blad:
                    print("Blad w algorytmie Kahna:", blad)
                    
            elif akcja == "Tarjan" or akcja == "tarjan":
                try:
                    print("Wynik Tarjana:", sortowanie_tarjan(moj_graf))
                except Exception as blad:
                    print("Blad w algorytmie Tarjana:", blad)
                    
            elif akcja.startswith("find"):
                kawalki_tekstu = akcja.split()
                if len(kawalki_tekstu) == 3:
                    u = int(kawalki_tekstu[1])
                    v = int(kawalki_tekstu[2])
                    if moj_graf.czy_istnieje_krawedz(u, v):
                        print(f"edge({u}, {v}) exists in the Graph")
                    else:
                        print(f"edge({u}, {v}) does not exist in the Graph")
                else:
                    print("Zle wpisano find. Wpisz np. find 1 2")
            

            elif akcja == "Visualize" or akcja == "vis":
                wszystkie_krawedzie = []
                for poczatek in range(1, moj_graf.liczba_wierzcholkow + 1):
                    dla_kogo = moj_graf.podaj_nastepnikow(poczatek)
                    for koniec in dla_kogo:
                        wszystkie_krawedzie.append((poczatek, koniec))

                rysuj_graf(wszystkie_krawedzie, "Wizualizacja aktualnego grafu")
        
                    
            elif akcja == "exit" or akcja == "quit":
                break
            else:
                print("Dostepne komendy: Print, Breath-first search, Depth-first search, Kahn, Tarjan, find, exit")
                
        except EOFError:
            break

if __name__ == "__main__":
    main()