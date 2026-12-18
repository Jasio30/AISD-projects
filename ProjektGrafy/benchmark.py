import time
import random
import os
import matplotlib.pyplot as plt

from grafy import GrafMacierzowy, GrafListowy, GrafKrawedziowy
from algorytmy import sortowanie_kahn, sortowanie_tarjan

def wygeneruj_krawedzie_dag(liczba_wierzcholkow, nasycenie_procent=40):

    wszystkie_krawedzie = []

    for poczatek in range(1, liczba_wierzcholkow + 1):
        for koniec in range(poczatek + 1, liczba_wierzcholkow + 1):
            wszystkie_krawedzie.append((poczatek, koniec))

    ile_wybrac = int((nasycenie_procent / 100.0) * len(wszystkie_krawedzie))
    return random.sample(wszystkie_krawedzie, ile_wybrac)

def main():

    if not os.path.exists("Figures"):
        os.makedirs("Figures")

    rozmiary = [50, 100, 150, 200, 250, 300, 350, 400]

    czasy_wyszukiwanie = {'matrix': [], 'list': [], 'table': []}
    czasy_kahn = {'matrix': [], 'list': [], 'table': []}
    czasy_tarjan = {'matrix': [], 'list': [], 'table': []}

    print("Rozpoczynam testy wydajnościowe. To może potrwać kilkanaście sekund...\n")

    for n in rozmiary:
        print(f"Testuję graf dla n = {n} wierzchołków...")
        krawedzie = wygeneruj_krawedzie_dag(n, nasycenie_procent=50)

        graf_macierz = GrafMacierzowy(n)
        graf_lista = GrafListowy(n)
        graf_tabela = GrafKrawedziowy(n)

        for u, v in krawedzie:
            graf_macierz.dodaj_krawedz(u, v)
            graf_lista.dodaj_krawedz(u, v)
            graf_tabela.dodaj_krawedz(u, v)

        reprezentacje = {
            'matrix': graf_macierz,
            'list': graf_lista,
            'table': graf_tabela
        }

        pary_do_szukania = [(random.randint(1, n), random.randint(1, n)) for _ in range(100)]

        for nazwa, graf in reprezentacje.items():
            start = time.perf_counter()
            for u, v in pary_do_szukania:
                graf.czy_istnieje_krawedz(u, v)
            koniec = time.perf_counter()

            sredni_czas_ms = ((koniec - start) * 1000) / len(pary_do_szukania)
            czasy_wyszukiwanie[nazwa].append(sredni_czas_ms)

        for nazwa, graf in reprezentacje.items():
            start = time.perf_counter()
            sortowanie_kahn(graf)
            koniec = time.perf_counter()
            czasy_kahn[nazwa].append((koniec - start) * 1000)

        for nazwa, graf in reprezentacje.items():
            start = time.perf_counter()
            sortowanie_tarjan(graf)
            koniec = time.perf_counter()
            czasy_tarjan[nazwa].append((koniec - start) * 1000)

    print("\nTesty zakończone! Generuję wykresy...")

    def rysuj_wykres(dane_slownik, tytul, nazwa_pliku, os_y_label="Czas (ms)"):
        plt.figure(figsize=(8, 6))

        plt.plot(rozmiary, dane_slownik['matrix'], marker='o', linestyle='-', linewidth=2, label='Macierz sąsiedztwa')
        plt.plot(rozmiary, dane_slownik['list'], marker='s', linestyle='--', linewidth=2, label='Lista następników')
        plt.plot(rozmiary, dane_slownik['table'], marker='^', linestyle='-.', linewidth=2, label='Lista krawędzi (Tabela)')

        plt.title(tytul, fontsize=14, fontweight='bold')
        plt.xlabel("Liczba wierzchołków (n)", fontsize=12)
        plt.ylabel(os_y_label, fontsize=12)
        plt.grid(True, linestyle=':', alpha=0.7)
        plt.legend(fontsize=10)

        plt.tight_layout()
        sciezka = os.path.join("Figures", nazwa_pliku)
        plt.savefig(sciezka, dpi=300)
        plt.close()

    rysuj_wykres(czasy_wyszukiwanie, "Wyszukiwanie krawędzi w zależności od wielkości grafu", "wykres_wyszukiwanie.png", "Średni czas (ms)")
    rysuj_wykres(czasy_kahn, "Czas wykonania algorytmu Kahna", "wykres_kahn.png")
    rysuj_wykres(czasy_tarjan, "Czas wykonania algorytmu Tarjana", "wykres_tarjan.png")

    print("Gotowe! Wykresy zostały zapisane w folderze 'Figures'. Możesz teraz skompilować sprawozdanie w LaTeX.")

if __name__ == "__main__":
    main()
