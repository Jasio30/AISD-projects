# Algorytmy i Struktury Danych (AISD)

Projects and reports for the *Algorytmy i Struktury Danych* course.

| Folder | Topic | Stack | Report |
| --- | --- | --- | --- |
| `ProjektAlgorytmy/` | Sorting algorithms (Insertion, Shell, Selection, Heap, Quick Sort) & benchmarks | C++, Python | `Sprawozdanie_1.pdf` |
| `ProjektDrzewa/` | BST, AVL (binary bisection), DSW rebalancing & TikZ export | Python | `Sprawozdanie_2.pdf` |
| `ProjektGrafy/` | Directed graph representations, BFS, DFS, Kahn & Tarjan topological sort | Python | `Sprawozdanie_3.pdf` |
| `ProjektAlgPowracanie/` | Undirected graphs, Hamiltonian cycle (backtracking), Eulerian cycle (Hierholzer) & TikZ export | Python | `Sprawozdanie_4.pdf` |
| `ProjektPlecak/` | 0/1 Knapsack problem (brute force vs. dynamic programming) & plots | Python | — |

## Requirements

- **Python 3** with `matplotlib` and `networkx` (plus `tkinter` for `ProjektAlgorytmy/gui.py`)
- **g++** to compile `ProjektAlgorytmy/sorter.cpp` (`g++ -O3 sorter.cpp -o sorter`)
- **pdflatex** (optional, for compiling exported TikZ graphs in `ProjektAlgPowracanie/`)
