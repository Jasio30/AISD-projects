class Graf:
    def __init__(self, liczba_wierzcholkow):
        self.liczba_wierzcholkow = liczba_wierzcholkow

    def dodaj_krawedz(self, poczatek, koniec): pass
    def usun_krawedz(self, poczatek, koniec): pass
    def podaj_nastepnikow(self, wierzcholek): pass
    def podaj_poprzednikow(self, wierzcholek): pass
    def czy_istnieje_krawedz(self, poczatek, koniec): pass
    def liczba_wszystkich_krawedzi(self): pass
    def skopiuj_graf(self): pass
    def wypisz_graf(self): pass


class GrafMacierzowy(Graf):
    def __init__(self, liczba_wierzcholkow):
        super().__init__(liczba_wierzcholkow)
        self.macierz = []
        for i in range(liczba_wierzcholkow):
            wiersz = [0] * liczba_wierzcholkow
            self.macierz.append(wiersz)

    def dodaj_krawedz(self, poczatek, koniec):
        self.macierz[poczatek - 1][koniec - 1] = 1

    def usun_krawedz(self, poczatek, koniec):
        self.macierz[poczatek - 1][koniec - 1] = 0

    def podaj_nastepnikow(self, wierzcholek):
        nastepnicy = []
        for i in range(self.liczba_wierzcholkow):
            if self.macierz[wierzcholek - 1][i] == 1:
                nastepnicy.append(i + 1)
        return nastepnicy

    def podaj_poprzednikow(self, wierzcholek):
        poprzednicy = []
        for i in range(self.liczba_wierzcholkow):
            if self.macierz[i][wierzcholek - 1] == 1:
                poprzednicy.append(i + 1)
        return poprzednicy

    def czy_istnieje_krawedz(self, poczatek, koniec):
        if self.macierz[poczatek - 1][koniec - 1] == 1:
            return True
        return False

    def liczba_wszystkich_krawedzi(self):
        suma_krawedzi = 0
        for wiersz in self.macierz:
            for komorka in wiersz:
                suma_krawedzi += komorka
        return suma_krawedzi

    def skopiuj_graf(self):
        nowy = GrafMacierzowy(self.liczba_wierzcholkow)
        for i in range(self.liczba_wierzcholkow):
            for j in range(self.liczba_wierzcholkow):
                nowy.macierz[i][j] = self.macierz[i][j]
        return nowy

    def wypisz_graf(self):
        print("Macierz sasiedztwa:")
        for wiersz in self.macierz:
            print(" ".join(str(liczba) for liczba in wiersz))


class GrafListowy(Graf):
    def __init__(self, liczba_wierzcholkow):
        super().__init__(liczba_wierzcholkow)
        self.lista_nastepnikow = {}
        self.lista_poprzednikow = {}
        for i in range(1, liczba_wierzcholkow + 1):
            self.lista_nastepnikow[i] = []
            self.lista_poprzednikow[i] = []

    def dodaj_krawedz(self, poczatek, koniec):
        if koniec not in self.lista_nastepnikow[poczatek]:
            self.lista_nastepnikow[poczatek].append(koniec)
            self.lista_poprzednikow[koniec].append(poczatek)

    def usun_krawedz(self, poczatek, koniec):
        if koniec in self.lista_nastepnikow[poczatek]:
            self.lista_nastepnikow[poczatek].remove(koniec)
            self.lista_poprzednikow[koniec].remove(poczatek)

    def podaj_nastepnikow(self, wierzcholek):
        return list(self.lista_nastepnikow[wierzcholek])

    def podaj_poprzednikow(self, wierzcholek):
        return list(self.lista_poprzednikow[wierzcholek])

    def czy_istnieje_krawedz(self, poczatek, koniec):
        if koniec in self.lista_nastepnikow[poczatek]:
            return True
        return False

    def liczba_wszystkich_krawedzi(self):
        suma = 0
        for sasiedzi in self.lista_nastepnikow.values():
            suma += len(sasiedzi)
        return suma

    def skopiuj_graf(self):
        nowy = GrafListowy(self.liczba_wierzcholkow)
        for u in self.lista_nastepnikow:
            for v in self.lista_nastepnikow[u]:
                nowy.dodaj_krawedz(u, v)
        return nowy

    def wypisz_graf(self):
        print("Lista nastepnikow:")
        for wierzcholek in range(1, self.liczba_wierzcholkow + 1):
            sasiedzi = self.lista_nastepnikow[wierzcholek]
            tekst_sasiadow = " ".join(str(v) for v in sasiedzi)
            print(f"{wierzcholek} -> {tekst_sasiadow}")


class GrafKrawedziowy(Graf):
    def __init__(self, liczba_wierzcholkow):
        super().__init__(liczba_wierzcholkow)
        self.krawedzie = []

    def dodaj_krawedz(self, poczatek, koniec):
        para = (poczatek, koniec)
        if para not in self.krawedzie:
            self.krawedzie.append(para)

    def usun_krawedz(self, poczatek, koniec):
        para = (poczatek, koniec)
        if para in self.krawedzie:
            self.krawedzie.remove(para)

    def podaj_nastepnikow(self, wierzcholek):
        nastepnicy = []
        for poczatek, koniec in self.krawedzie:
            if poczatek == wierzcholek:
                nastepnicy.append(koniec)
        return nastepnicy

    def podaj_poprzednikow(self, wierzcholek):
        poprzednicy = []
        for poczatek, koniec in self.krawedzie:
            if koniec == wierzcholek:
                poprzednicy.append(poczatek)
        return poprzednicy

    def czy_istnieje_krawedz(self, poczatek, koniec):
        para = (poczatek, koniec)
        if para in self.krawedzie:
            return True
        return False

    def liczba_wszystkich_krawedzi(self):
        return len(self.krawedzie)

    def skopiuj_graf(self):
        nowy = GrafKrawedziowy(self.liczba_wierzcholkow)
        nowy.krawedzie = list(self.krawedzie)
        return nowy

    def wypisz_graf(self):
        print("Lista krawedzi:")
        for poczatek, koniec in self.krawedzie:
            print(f"{poczatek} -> {koniec}")