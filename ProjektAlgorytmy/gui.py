import tkinter as tk
from tkinter import messagebox, ttk
import os
import subprocess

from manager import stworz_tablice, nazwa_typu, nazwa_algorytmu, PROGRAM_CPP

def run_manual():
    try:
        n = int(entry_n.get())
        typ = str(combo_typ.current() + 1)
        algo = str(combo_algo.current() + 1)
        
 
        dane = stworz_tablice(typ, n)
        with open("dane.txt", "w") as plik:
             for liczba in dane:
                plik.write(str(liczba) + "\n")
        

        with open("dane_meta.txt", "w") as plik_meta:
             plik_meta.write(f"{n}\n{nazwa_typu(typ)}")
            

        if not os.path.exists(PROGRAM_CPP):
            messagebox.showerror("Błąd", f"Nie znaleziono {PROGRAM_CPP}")
            return

        wynik = subprocess.run([PROGRAM_CPP, algo], capture_output=True, text=True)
        czas = wynik.stdout.strip()
        

        if not os.path.exists("wyniki"):
            os.makedirs("wyniki")
            
        sciezka = f"wyniki/{nazwa_algorytmu(algo)}-{nazwa_typu(typ)}-{n}.txt"
        with open(sciezka, "w") as plik_wynik:
            plik_wynik.write(czas)
            
        messagebox.showinfo("Sukces", f"Algorytm: {nazwa_algorytmu(algo)}\nCzas: {czas} ms\nWynik zapisany do: {sciezka}")
    except ValueError:
        messagebox.showerror("Błąd", "Proszę podać poprawną liczbę dla N")
    except Exception as e:
        messagebox.showerror("Błąd", str(e))

def run_automatic():
    try:
        if not os.path.exists(PROGRAM_CPP):
            messagebox.showerror("Błąd", f"Nie znaleziono {PROGRAM_CPP}")
            return

        if not os.path.exists("wyniki"):
            os.makedirs("wyniki")


        rozmiary = [1000, 2000, 3000, 4000, 5000, 6000, 7000, 8000, 9000, 10000]
        algorytmy_id = ["1", "2", "3", "4", "5", "6"]
        typy_id = ["1", "2", "3", "4", "5"]

        messagebox.showinfo("Status", "Rozpoczeto testy.")
        
        for algo in algorytmy_id:
            for typ in typy_id:
                for n in rozmiary:
                    dane = stworz_tablice(typ, n)
                    with open("dane.txt", "w") as plik:
                        for liczba in dane:
                            plik.write(str(liczba) + "\n")

                    wynik = subprocess.run([PROGRAM_CPP, algo], capture_output=True, text=True)
                    czas = wynik.stdout.strip()

                    n_algo = nazwa_algorytmu(algo)
                    n_typu = nazwa_typu(typ)
                    sciezka = f"wyniki/{n_algo}-{n_typu}-{n}.txt"
                    with open(sciezka, "w") as plik_wynik:
                        plik_wynik.write(czas)
        
        messagebox.showinfo("Sukces", "Testy automatyczne zakończone")
    except Exception as e:
        messagebox.showerror("Błąd", str(e))

def clear_files():
    try:
        files_to_remove = ["dane.txt", "dane_meta.txt", "posortowane.txt"]
        for f in files_to_remove:
            if os.path.exists(f): os.remove(f)
        
        for folder in ["wyniki", "wykresy_gotowe"]:
            if os.path.exists(folder):
                for f in os.listdir(folder):
                    os.remove(os.path.join(folder, f))
        
        messagebox.showinfo("Wyczyszczono dane", "Wyczyszczono dane, wyniki i wykresy")
    except Exception as e:
        messagebox.showerror("Błąd", str(e))

def run_wykresy():
    try:
        if os.path.exists("wyniki"):
            if not os.listdir("wyniki"):
                messagebox.showwarning("Nie znaleziono wyników", "Nie znaleziono wyników w folderze 'wyniki'")
                return
                
        subprocess.run(["python3", "wykresy.py"], check=True)
        messagebox.showinfo("Sukces", "Wykresy wygenerowane pomyślnie")
    except Exception as e:
        messagebox.showerror("Błąd podczas generowania wykresów", str(e))




root = tk.Tk()
root.title("Algorytmy GUI")
root.geometry("450x400")

tk.Label(root, text="Ilosc elementow (n):").grid(row=0, column=0, padx=10, pady=5, sticky="w")
entry_n = tk.Entry(root)
entry_n.grid(row=0, column=1, padx=10, pady=5, sticky="ew")
entry_n.insert(0, "1000")


tk.Label(root, text="Typ danych:").grid(row=1, column=0, padx=10, pady=5, sticky="w")
typy = ["Losowe", "Rosnace", "Malejace", "Stale", "A-ksztaltne"]
combo_typ = ttk.Combobox(root, values=typy, state="readonly")
combo_typ.grid(row=1, column=1, padx=10, pady=5, sticky="ew")
combo_typ.current(0)


tk.Label(root, text="Algorytm:").grid(row=2, column=0, padx=10, pady=5, sticky="w")
algorytmy = ["Insertion", "Shell", "Selection", "Heap", "Quick (Lewy)", "Quick (Losowy)"]
combo_algo = ttk.Combobox(root, values=algorytmy, state="readonly")
combo_algo.grid(row=2, column=1, padx=10, pady=5, sticky="ew")
combo_algo.current(0)




tk.Button(root, text="TRYB MANUALNY", command=run_manual, bg="lightblue").grid(row=3, column=0, columnspan=2, pady=10, sticky="ew", padx=20)

tk.Button(root, text="TRYB AUTOMATYCZNY", command=run_automatic, bg="lightgreen").grid(row=4, column=0, columnspan=2, pady=10, sticky="ew", padx=20)

tk.Button(root, text="WYGENERUJ WYKRESY", command=run_wykresy, bg="yellow").grid(row=5, column=0, columnspan=2, pady=10, sticky="ew", padx=20)

tk.Button(root, text="WYCZYSC DANE", command=clear_files, bg="salmon").grid(row=6, column=0, columnspan=2, pady=10, sticky="ew", padx=20)




root.columnconfigure(1, weight=1)

root.mainloop()
