import networkx as nx
import matplotlib.pyplot as plt

def rysuj_graf(krawedzie, tytul="Wizualizacja Grafu"):

    G = nx.DiGraph()

    G.add_edges_from(krawedzie)

    uklad = nx.spring_layout(G, seed=42)

    plt.figure(figsize=(8, 6))

    nx.draw(
        G, uklad,
        with_labels=True,
        node_color='lightblue',
        node_size=2000,
        edge_color='gray',
        font_size=14,
        font_weight='bold',
        arrows=True,
        arrowsize=20
    )

    plt.title(tytul, fontsize=16)
    plt.show()

if __name__ == "__main__":

    graf_z_cyklem = [
        (1, 2), 
        (2, 3), 
        (3, 1)
    ]

    graf_acykliczny = [
        (1, 2), (1, 3),
        (2, 4),
        (3, 4), (3, 5),
        (4, 6),
        (5, 6)
    ]

    print("Generuję pierwszy graf (z cyklem)... Zamknij okno, aby zobaczyć drugi.")
    rysuj_graf(graf_z_cyklem, "Graf z Cyklem (Nie-DAG)")

    print("Generuję drugi graf (acykliczny)...")
    rysuj_graf(graf_acykliczny, "Prawidłowy Graf Acykliczny Skierowany (DAG)")
