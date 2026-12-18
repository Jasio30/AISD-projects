def eksportuj_do_tikz(graf, nazwa_pliku="graf_wizualizacja.tex"):
    n = graf.liczba_wierzcholkow
    
    promien = max(3.0, n * 0.4) 

    with open(nazwa_pliku, 'w') as f:
        f.write("\\documentclass[tikz,border=10pt]{standalone}\n")
        f.write("\\begin{document}\n")
        f.write("\\begin{tikzpicture}[\n")
        f.write("  node distance=2cm,\n")
        f.write("  main node/.style={circle, draw, font=\\sffamily\\large\\bfseries, minimum size=8mm}\n")
        f.write("]\n\n")

        f.write("  % Wierzcholki\n")
        for i in range(1, n + 1):
            kat = (i - 1) * (360.0 / n)
            f.write(f"  \\node[main node] ({i}) at ({kat}:{promien}) {{{i}}};\n")

        f.write("\n  % Krawedzie\n")
        
        for u in range(1, n + 1):
            sasiedzi = graf.podaj_nastepnikow(u)
            for v in sasiedzi:
                if u < v:
                    f.write(f"  \\draw ({u}) -- ({v});\n")

        f.write("\n\\end{tikzpicture}\n")
        f.write("\\end{document}\n")