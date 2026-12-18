import sys
import os
import subprocess
from grafy import Graf
from generatory import generuj_graf_hamiltonowski, generuj_graf_niehamiltonowski
from algorytmy import cykl_eulera, cykl_hamiltona
from eksport import eksportuj_do_tikz

class Color:
    RED = "\033[0;31m"
    GREEN = "\033[0;32m"
    YELLOW = "\033[1;33m"
    PURPLE = "\033[0;35m"
    NC = "\033[0m"


def bezpieczny_input(prompt, oczekiwany_typ=int):
    while True:
        try:
            wartosc = input(prompt)
            if oczekiwany_typ == int:
                return int(wartosc)
            return wartosc
        except ValueError:
            print(f"{Color.RED}[Błąd]{Color.NC} Nieprawidłowy format. Wpisz liczbę całkowitą {Color.YELLOW}(int){Color.NC}.")

def main():
    if len(sys.argv) < 2:
        print(f"{Color.RED}[Błąd]{Color.NC} Podaj flage {Color.YELLOW}--hamilton{Color.NC} lub {Color.YELLOW}--non-hamilton{Color.NC}.")
        return

    tryb = sys.argv[1]
    
    if tryb == "--hamilton" or tryb == "-h":
        tryb = "--hamilton"
        while True:
            liczba_wierzcholkow = bezpieczny_input(f"{Color.PURPLE}nodes> {Color.NC}")
            if liczba_wierzcholkow > 10:
                break
            print(f"{Color.RED}[Błąd]{Color.NC} Wymagane więcej niż {Color.YELLOW}10{Color.NC} wierzchołków dla grafu hamiltonowskiego.")
        
        max_krawedzi = (liczba_wierzcholkow * (liczba_wierzcholkow - 1)) // 2

        min_nasycenie = int((liczba_wierzcholkow / max_krawedzi) * 100) + 1

        while True:
            nasycenie = bezpieczny_input(f"{Color.PURPLE}saturation> {Color.NC}")
            if min_nasycenie <= nasycenie <= 100:
                break
            print(f"{Color.RED}[Błąd]{Color.NC} Nasycenie musi być liczbą z przedziału od {Color.YELLOW}0{Color.NC} do {Color.YELLOW}100{Color.NC}. Minimalnie nasycenie dla {Color.YELLOW}{liczba_wierzcholkow}{Color.NC} wierzchołków to {Color.YELLOW}{min_nasycenie}%{Color.NC}.")
        
    elif tryb == "--non-hamilton" or tryb == "-nh":
        while True:
            liczba_wierzcholkow = bezpieczny_input(f"{Color.PURPLE}nodes> {Color.NC}")
            if liczba_wierzcholkow >= 3: 
                break
            print(f"{Color.RED}[Błąd]{Color.NC} Graf musi mieć przynajmniej {Color.YELLOW}3{Color.NC} wierzchołki, aby móc izolować jeden z nich.")
        nasycenie = 50
    else:
        print(f"{Color.RED}[Błąd]{Color.NC} Błędny argument. Podaj {Color.YELLOW}--hamilton{Color.NC} lub {Color.YELLOW}--non-hamilton{Color.NC}")
        return

    moj_graf = Graf(liczba_wierzcholkow)

    try:
        if tryb == "--hamilton":
            generuj_graf_hamiltonowski(moj_graf, nasycenie)
        else:
            generuj_graf_niehamiltonowski(moj_graf, nasycenie)
    except Exception as e:
        print(f"{Color.RED}[Błąd generowania grafu]{Color.NC}: {e}")
        return

    while True:
        try:
            akcja = input(f"{Color.PURPLE}action> {Color.NC}").strip().lower()
            
            if akcja == "print":
                moj_graf.wypisz_graf()
                
            elif akcja == "euler":
                wynik = cykl_eulera(moj_graf)
                if wynik:
                    print(f"{Color.GREEN}[Sukces]{Color.NC} Cykl Eulera: {Color.YELLOW}{ ' - '.join(map(str, wynik))}{Color.NC}")
                else:
                    print(f"{Color.RED}[Błąd]{Color.NC} Graf nie posiada cyklu Eulera (nieparzyste stopnie lub izolowany węzeł).")
                    
            elif akcja == "hamilton":
                wynik = cykl_hamiltona(moj_graf)
                if wynik:
                    print(f"{Color.GREEN}[Sukces]{Color.NC} Cykl Hamiltona: {Color.YELLOW}{ ' - '.join(map(str, wynik))}{Color.NC}")
                else:
                    print(f"{Color.RED}[Błąd]{Color.NC} Graf nie posiada cyklu Hamiltona.")
            
            elif akcja == "export":
                nazwa = input(f"{Color.PURPLE}Podaj nazwe pliku> {Color.NC}").strip()
                if not nazwa:
                    nazwa = "graf_wizualizacja.tex"
                    
                eksportuj_do_tikz(moj_graf, nazwa)
                print(f"{Color.GREEN}[Sukces]{Color.NC} Graf został wyeksportowany do pliku: {nazwa}")
                
                kompiluj = input(f"{Color.PURPLE}Czy skompilować .tex do PDF? (y/n){Color.NC}> ").strip().lower()
                if kompiluj == 'y':

                    if not os.path.exists("temps"):
                        os.makedirs("temps")
                        
                    print("Kompilowanie...")
                    try:
                        wynik = subprocess.run(
                            ["pdflatex", "-output-directory=temps", nazwa],
                            stdout=subprocess.DEVNULL,
                            stderr=subprocess.PIPE,
                            text=True
                        )
                        
                        if wynik.returncode == 0:
                            print(f"{Color.GREEN}[Sukces]{Color.NC} Plik PDF został skompilowany.")
                            
                            nazwa_pdf = nazwa.replace('.tex', '.pdf')
                            sciezka_zrodlowa = os.path.join("temps", nazwa_pdf)
                            sciezka_docelowa = os.path.join(".", nazwa_pdf)
                            
                            try:
                                os.rename(sciezka_zrodlowa, sciezka_docelowa)
                                print(f"{Color.GREEN}[Sukces]{Color.NC} Plik PDF został zapisany.")
                            except Exception as e:
                                print(f"{Color.RED}[Błąd]{Color.NC} Nie udało się przenieść pliku PDF: {e}")
                        else:
                            print(f"{Color.RED}[Błąd]{Color.NC} Wystąpił problem podczas kompilacji LaTeXa.")
                            if wynik.stderr:
                                print(f"Szczegóły błędu:\n{wynik.stderr}")
                                
                    except FileNotFoundError:
                        print(f"{Color.RED}[Błąd]{Color.NC} Nie znaleziono polecenia 'pdflatex' w Twoim systemie Linux.")
                        print(f"{Color.YELLOW}Zainstaluj je komendą: sudo apt install texlive-latex-base texlive-pictures texlive-latex-extra{Color.NC}")

            elif akcja in ["exit", "quit", "q", "x"]:
                break
                
            else:
                print(f"Dostępne komendy: {Color.YELLOW}print, euler, hamilton, export, exit{Color.NC}")
                
        except EOFError:
            break
        except Exception as e:
            print(f"{Color.RED}[Niespodziewany błąd]{Color.NC}: {e}")

if __name__ == "__main__":
    main()