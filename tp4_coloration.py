import streamlit as st
import networkx as nx
import matplotlib.pyplot as plt
import matplotlib.colors as mcolors

def dsatur_coloring(G):
    """Algorithme DSATUR pour colorer le graphe G."""
    colors = {}
    saturation = {node: 0 for node in G.nodes()}
    degrees = dict(G.degree())
    uncolored = set(G.nodes())

    while uncolored:
        node = max(uncolored, key=lambda n: (saturation[n], degrees[n]))
        neighbor_colors = {colors[neigh] for neigh in G.neighbors(node) if neigh in colors}
        color = 0
        while color in neighbor_colors:
            color += 1
        colors[node] = color
        uncolored.remove(node)
        for neigh in G.neighbors(node):
            if neigh in uncolored:
                neighbor_colors = {colors[n] for n in G.neighbors(neigh) if n in colors}
                saturation[neigh] = len(neighbor_colors)
    return colors

# Générer une liste de couleurs uniques à partir de matplotlib
def generate_color_names(n):
    all_colors = list(mcolors.CSS4_COLORS.keys())  # ~148 couleurs
    if n <= len(all_colors):
        return all_colors[:n]
    else:
        # Répéter certaines couleurs si n > 148
        multiples = (n // len(all_colors)) + 1
        return (all_colors * multiples)[:n]

def show_tp4():
    st.title("🎨 TP4 : Coloration de Graphe avec DSATUR")

    col1, col2 = st.columns([1, 2])

    with col1:
        st.subheader("Paramètres du graphe")
        n_str = st.text_input("Nombre de sommets", "5")
        p_str = st.text_input("Probabilité d'arête (0 à 1)", "0.3")

    with col2:
        try:
            n = int(n_str)
            p = float(p_str)
            if n < 1 or p < 0 or p > 1:
                st.error("Valeurs invalides. Sommets > 0 et 0 ≤ probabilité ≤ 1")
            else:
                G = nx.erdos_renyi_graph(n, p)
                colors = dsatur_coloring(G)

                # Palette de noms de couleurs
                color_list = generate_color_names(len(set(colors.values())))
                color_names = {node: color_list[colors[node]] for node in G.nodes()}

                color_map = [color_names[node] for node in G.nodes()]

                fig, ax = plt.subplots(figsize=(6,4))
                nx.draw(G, with_labels=True, node_color=color_map, node_size=800, font_color='white', ax=ax)
                st.pyplot(fig)

                st.subheader("🎯 Couleurs des sommets :")
                st.table(color_names)

        except ValueError:
            st.info("Entrez un nombre entier pour les sommets et un nombre entre 0 et 1 pour la probabilité.")
  