def przeszukiwanie_wszerz_bfs(graf):
    odwiedzone_wierzcholki = []
    wynik_przeszukiwania = []
    kolejka = []

    for startowy in range(1, graf.liczba_wierzcholkow + 1):
        if startowy not in odwiedzone_wierzcholki:
            odwiedzone_wierzcholki.append(startowy)
            kolejka.append(startowy)

            while len(kolejka) > 0:
                obecny_wierzcholek = kolejka.pop(0)
                wynik_przeszukiwania.append(obecny_wierzcholek)

                sasiedzi = graf.podaj_nastepnikow(obecny_wierzcholek)
                for sasiad in sasiedzi:
                    if sasiad not in odwiedzone_wierzcholki:
                        odwiedzone_wierzcholki.append(sasiad)
                        kolejka.append(sasiad)

    return wynik_przeszukiwania

def przeszukiwanie_w_glab_dfs(graf):
    odwiedzone_wierzcholki = []
    wynik_przeszukiwania = []

    def wejdz_w_glab(wierzcholek):
        odwiedzone_wierzcholki.append(wierzcholek)
        wynik_przeszukiwania.append(wierzcholek)
        
        sasiedzi = graf.podaj_nastepnikow(wierzcholek)
        for sasiad in sasiedzi:
            if sasiad not in odwiedzone_wierzcholki:
                wejdz_w_glab(sasiad)

    for startowy in range(1, graf.liczba_wierzcholkow + 1):
        if startowy not in odwiedzone_wierzcholki:
            wejdz_w_glab(startowy)

    return wynik_przeszukiwania


def sortowanie_kahn(graf):
    kopia = graf.skopiuj_graf()
    posortowana_lista = []
    wierzcholki_bez_poprzednikow = []

    for w in range(1, kopia.liczba_wierzcholkow + 1):
        poprzednicy = kopia.podaj_poprzednikow(w)
        if len(poprzednicy) == 0:
            wierzcholki_bez_poprzednikow.append(w)

    while len(wierzcholki_bez_poprzednikow) > 0:
        obecny = wierzcholki_bez_poprzednikow.pop(0)
        posortowana_lista.append(obecny)

        sasiedzi = kopia.podaj_nastepnikow(obecny)
        for sasiad in sasiedzi:
            kopia.usun_krawedz(obecny, sasiad)
            if len(kopia.podaj_poprzednikow(sasiad)) == 0:
                wierzcholki_bez_poprzednikow.append(sasiad)

    if kopia.liczba_wszystkich_krawedzi() > 0:
        raise Exception("Graf ma cykl (nie jest DAG)")

    return posortowana_lista


def sortowanie_tarjan(graf):
    odwiedzone_na_stale = []
    odwiedzone_tymczasowo = []
    posortowana_lista = []

    def odwiedz(wierzcholek):
        if wierzcholek in odwiedzone_na_stale:
            return 
        if wierzcholek in odwiedzone_tymczasowo:
            raise Exception("Graf ma cykl (nie jest DAG)")

        odwiedzone_tymczasowo.append(wierzcholek)

        sasiedzi = graf.podaj_nastepnikow(wierzcholek)
        for sasiad in sasiedzi:
            odwiedz(sasiad)

        odwiedzone_tymczasowo.remove(wierzcholek)
        odwiedzone_na_stale.append(wierzcholek)
        
        posortowana_lista.insert(0, wierzcholek)

    for w in range(1, graf.liczba_wierzcholkow + 1):
        if w not in odwiedzone_na_stale:
            odwiedz(w)

    return posortowana_lista