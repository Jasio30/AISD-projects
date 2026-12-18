def cykl_eulera(graf):
    
    kopia_grafu = graf.skopiuj_graf()
    
    for w in range(1, kopia_grafu.liczba_wierzcholkow + 1):
        if len(kopia_grafu.podaj_nastepnikow(w)) % 2 != 0:
            return None 
            
    stos = [1]
    cykl = []
    
    while len(stos) > 0:
        obecny_w = stos[-1]
        sasiedzi = kopia_grafu.podaj_nastepnikow(obecny_w)
        
        if len(sasiedzi) > 0:
            kolejny = sasiedzi[0]
            stos.append(kolejny)
            kopia_grafu.usun_krawedz(obecny_w, kolejny)
        else:
            cykl.append(stos.pop())
            
    return cykl[::-1]


def cykl_hamiltona(graf):
    
    n = graf.liczba_wierzcholkow
    sciezka = [1]
    odwiedzone = set([1])
    
    def backtrack(obecny_wierzcholek):
        if len(sciezka) == n:
            if graf.czy_istnieje_krawedz(obecny_wierzcholek, 1):
                sciezka.append(1)
                return True
            return False
            
        sasiedzi = graf.podaj_nastepnikow(obecny_wierzcholek)
        for sasiad in sasiedzi:
            if sasiad not in odwiedzone:
                odwiedzone.add(sasiad)
                sciezka.append(sasiad)
                
                if backtrack(sasiad):
                    return True
                    
                sciezka.pop()
                odwiedzone.remove(sasiad)
                
        return False

    if backtrack(1):
        return sciezka
    else:
        return None