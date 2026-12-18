class Graf:
    def __init__(self, liczba_wierzcholkow):
        self.liczba_wierzcholkow = liczba_wierzcholkow
        self.lista_sasiedztwa = {i: [] for i in range(1, liczba_wierzcholkow + 1)}

    def dodaj_krawedz(self, poczatek, koniec):
        if koniec not in self.lista_sasiedztwa[poczatek]:
            self.lista_sasiedztwa[poczatek].append(koniec)
        if poczatek not in self.lista_sasiedztwa[koniec]:
            self.lista_sasiedztwa[koniec].append(poczatek)

    def usun_krawedz(self, poczatek, koniec):
        if koniec in self.lista_sasiedztwa[poczatek]:
            self.lista_sasiedztwa[poczatek].remove(koniec)
        if poczatek in self.lista_sasiedztwa[koniec]:
            self.lista_sasiedztwa[koniec].remove(poczatek)

    def podaj_nastepnikow(self, wierzcholek):
        return list(self.lista_sasiedztwa[wierzcholek])

    def czy_istnieje_krawedz(self, poczatek, koniec):
        return koniec in self.lista_sasiedztwa[poczatek]

    def liczba_wszystkich_krawedzi(self):
        suma = sum(len(sasiedzi) for sasiedzi in self.lista_sasiedztwa.values())
        return suma // 2

    def skopiuj_graf(self):
        nowy = Graf(self.liczba_wierzcholkow)
        for w, sasiedzi in self.lista_sasiedztwa.items():
            nowy.lista_sasiedztwa[w] = list(sasiedzi) 
        return nowy

    def wypisz_graf(self):
        print("Lista sasiedztwa:")
        for w, sasiedzi in self.lista_sasiedztwa.items():
            print(f"{w} -> {' '.join(map(str, sasiedzi))}")