import random

def generuj_graf_hamiltonowski(graf, nasycenie_procent):
    
    
    n = graf.liczba_wierzcholkow
        
    wierzcholki = list(range(1, n + 1))
    random.shuffle(wierzcholki)
    
    for i in range(n):
        u = wierzcholki[i]
        v = wierzcholki[(i + 1) % n]
        graf.dodaj_krawedz(u, v)
        
    max_krawedzi = (n * (n - 1)) // 2
    docelowe_krawedzie = int(max_krawedzi * (nasycenie_procent / 100.0))
    
    ile_prob_zostalo = max_krawedzi * 10
    while graf.liczba_wszystkich_krawedzi() < docelowe_krawedzie and ile_prob_zostalo > 0:
        ile_prob_zostalo -= 1
        
        wierzcholi_rng = random.sample(wierzcholki, 3)
        a, b, c = wierzcholi_rng[0], wierzcholi_rng[1], wierzcholi_rng[2]
        
        if not (graf.czy_istnieje_krawedz(a, b) or \
                graf.czy_istnieje_krawedz(b, c) or \
                graf.czy_istnieje_krawedz(c, a)):
            
            graf.dodaj_krawedz(a, b)
            graf.dodaj_krawedz(b, c)
            graf.dodaj_krawedz(c, a)

def generuj_graf_niehamiltonowski(graf, nasycenie_procent):
    
    
    n = graf.liczba_wierzcholkow

        
    max_krawedzi_calkowite = (n * (n - 1)) // 2
    docelowe_krawedzie = int(max_krawedzi_calkowite * (nasycenie_procent / 100.0))
    
    max_krawedzi_podgraf = ((n - 1) * (n - 2)) // 2
        
    wszystkie_krawedzie_podgrafu = []
    for u in range(1, n):
        for v in range(u + 1, n):
            wszystkie_krawedzie_podgrafu.append((u, v))
            
    wybrane = random.sample(wszystkie_krawedzie_podgrafu, docelowe_krawedzie)
    for u, v in wybrane:
        graf.dodaj_krawedz(u, v)
