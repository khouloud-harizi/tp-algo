# tp3_heap_sort.py
import streamlit as st
import matplotlib.pyplot as plt
import numpy as np
import time
import random

# =============================================================================
# Merge Sort Implementation
# =============================================================================

def merge_sort(arr, steps=None, description=None):
    """
    Trie un tableau en utilisant l'algorithme de tri fusion
    """
    if steps is None:
        steps = []
    if description is None:
        description = []
    
    # Ajouter l'état initial
    if not steps:
        steps.append(arr.copy())
        description.append("Début du tri fusion")
    
    if len(arr) > 1:
        # Diviser le tableau en deux
        mid = len(arr) // 2
        left_half = arr[:mid]
        right_half = arr[mid:]
        
        if steps is not None:
            steps.append(arr.copy())
            description.append(f"Division: {left_half} | {right_half}")
        
        # Trier récursivement les deux moitiés
        merge_sort(left_half, steps, description)
        merge_sort(right_half, steps, description)
        
        # Fusionner les moitiés triées
        i = j = k = 0
        
        while i < len(left_half) and j < len(right_half):
            if left_half[i] <= right_half[j]:
                arr[k] = left_half[i]
                i += 1
            else:
                arr[k] = right_half[j]
                j += 1
            k += 1
        
        # Copier les éléments restants
        while i < len(left_half):
            arr[k] = left_half[i]
            i += 1
            k += 1
        
        while j < len(right_half):
            arr[k] = right_half[j]
            j += 1
            k += 1
        
        if steps is not None:
            steps.append(arr.copy())
            description.append(f"Fusion: {arr}")

def merge_sort_wrapper(arr, steps=None, description=None):
    """
    Wrapper pour le tri fusion qui gère les étapes
    """
    if steps is not None:
        steps.clear()
        if description is not None:
            description.clear()
    
    arr_copy = arr.copy()
    merge_sort(arr_copy, steps, description)
    return arr_copy

# =============================================================================
# Visualization Functions
# =============================================================================

def visualize_sorting_steps(steps, descriptions, title):
    """
    Visualise les étapes du tri fusion
    """
    if not steps:
        return None

    n_steps = len(steps)
    
    # Limiter le nombre d'étapes affichées pour éviter la surcharge
    max_display_steps = 10
    if n_steps > max_display_steps:
        # Sélectionner des étapes représentatives
        indices = [0] + list(range(1, n_steps-1, n_steps//max_display_steps)) + [n_steps-1]
        steps = [steps[i] for i in indices if i < n_steps]
        descriptions = [descriptions[i] for i in indices if i < n_steps]
        n_steps = len(steps)

    fig, axes = plt.subplots(1, n_steps, figsize=(max(15, n_steps * 3), 6))

    if n_steps == 1:
        axes = [axes]

    for idx, (step, desc) in enumerate(zip(steps, descriptions)):
        ax = axes[idx]
        bars = ax.bar(range(len(step)), step, color="lightblue", edgecolor="black")

        # Colorer les éléments qui ont changé
        if idx > 0:
            prev_step = steps[idx - 1]
            for j in range(min(len(step), len(prev_step))):
                if step[j] != prev_step[j]:
                    bars[j].set_color("red")

        ax.set_title(f"Étape {idx+1}\n{desc}", fontsize=10)
        ax.set_xlabel("Index")
        ax.set_ylabel("Valeur")
        ax.grid(True, alpha=0.3)

        # Ajouter les valeurs sur les barres
        for bar in bars:
            height = bar.get_height()
            ax.text(
                bar.get_x() + bar.get_width() / 2.0,
                height,
                f"{int(height)}",
                ha="center",
                va="bottom",
                fontsize=8,
            )

    plt.suptitle(title, fontsize=14, fontweight="bold")
    plt.tight_layout()

    return fig

def visualize_comparison(original, sorted_array, time_taken):
    """
    Visualise la comparaison avant/après le tri
    """
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))

    # Graphique avant tri
    bars1 = ax1.bar(
        range(len(original)), original, color="lightcoral", edgecolor="black"
    )
    ax1.set_title("Avant le Tri", fontsize=12, fontweight="bold")
    ax1.set_xlabel("Index")
    ax1.set_ylabel("Valeur")
    ax1.grid(True, alpha=0.3)

    # Graphique après tri
    bars2 = ax2.bar(
        range(len(sorted_array)), sorted_array, color="lightgreen", edgecolor="black"
    )
    ax2.set_title("Après le Tri", fontsize=12, fontweight="bold")
    ax2.set_xlabel("Index")
    ax2.set_ylabel("Valeur")
    ax2.grid(True, alpha=0.3)

    # Ajouter les valeurs sur les barres
    for bars, ax in zip([bars1, bars2], [ax1, ax2]):
        for bar in bars:
            height = bar.get_height()
            ax.text(
                bar.get_x() + bar.get_width() / 2.0,
                height,
                f"{int(height)}",
                ha="center",
                va="bottom",
                fontsize=8,
            )

    plt.suptitle(
        f"Tri Fusion - Temps d'exécution: {time_taken:.6f} secondes",
        fontsize=14,
        fontweight="bold",
    )
    plt.tight_layout()

    return fig

# =============================================================================
# Performance Analysis
# =============================================================================

def generate_test_cases():
    """
    Génère différents cas de test pour l'analyse de performance
    """
    test_cases = {
        "Petit tableau aléatoire": [random.randint(1, 50) for _ in range(10)],
        "Tableau trié": list(range(1, 16)),
        "Tableau inversé": list(range(15, 0, -1)),
        "Tableau avec doublons": [
            random.choice([1, 2, 3, 5, 8, 13]) for _ in range(15)
        ],
        "Moyen tableau aléatoire": [random.randint(1, 100) for _ in range(30)],
        "Grand tableau aléatoire": [random.randint(1, 200) for _ in range(50)],
    }
    return test_cases

def analyze_performance():
    """
    Analyse les performances du tri fusion sur différentes tailles
    """
    sizes = [10, 50, 100, 200, 500, 1000, 2000]
    times = []

    for size in sizes:
        # Générer un tableau aléatoire
        arr = [random.randint(1, 1000) for _ in range(size)]

        # Mesurer le temps d'exécution
        start_time = time.time()
        merge_sort_wrapper(arr.copy())
        end_time = time.time()

        times.append(end_time - start_time)

    return sizes, times

def plot_performance(sizes, times):
    """
    Trace le graphique de performance
    """
    fig, ax = plt.subplots(figsize=(10, 6))

    ax.plot(sizes, times, "o-", linewidth=2, markersize=8, color="steelblue")
    ax.set_xlabel("Taille du tableau", fontsize=12)
    ax.set_ylabel("Temps d'exécution (secondes)", fontsize=12)
    ax.set_title("Performance du Tri Fusion", fontsize=14, fontweight="bold")
    ax.grid(True, alpha=0.3)

    # Ajouter les valeurs sur les points
    for i, (size, t) in enumerate(zip(sizes, times)):
        ax.annotate(
            f"{t:.4f}s",
            (size, t),
            textcoords="offset points",
            xytext=(0, 10),
            ha="center",
            fontsize=8,
        )

    return fig

# =============================================================================
# Educational Content
# =============================================================================

def show_educational_content():
    """
    Affiche le contenu pédagogique sur le tri fusion
    """
    st.markdown(
        """
    ## 📚 Théorie du Tri Fusion
    
    ### Principe de Base
    Le **tri fusion** (Merge Sort) est un algorithme de tri basé sur la technique **"diviser pour régner"**. 
    Il s'agit d'un tri par comparaison avec une complexité temporelle de **O(n log n)** dans tous les cas.

    ### Étapes de l'Algorithme
    
    1. **Diviser** :
       - Diviser récursivement le tableau en deux moitiés jusqu'à obtenir des sous-tableaux de taille 1
       - Complexité: O(log n) divisions
    
    2. **Fusionner** :
       - Fusionner les sous-tableaux triés deux à deux pour former des tableaux plus grands triés
       - Complexité: O(n) par niveau de fusion
    
    3. **Combiner** :
       - Répéter la fusion jusqu'à obtenir le tableau complet trié
       - Complexité totale: O(n log n)

    ### Complexités
    - **Meilleur cas**: O(n log n)
    - **Cas moyen**: O(n log n)
    - **Pire cas**: O(n log n)
    - **Mémoire**: O(n) - nécessite un tableau temporaire

    ### Avantages et Inconvénients
    
    **✅ Avantages**:
    - Complexité garantie O(n log n) dans tous les cas
    - Algorithme stable (préserve l'ordre des éléments égaux)
    - Performance prévisible
    - Parallélisable

    **❌ Inconvénients**:
    - Utilise de la mémoire supplémentaire O(n)
    - Overhead de la récursion
    - Moins efficace que QuickSort pour les petits tableaux

    ### Applications
    - Tri de grandes bases de données
    - Systèmes où la stabilité est importante
    - Tri de listes chaînées
    - Algorithmes de tri externes
    """
    )

    # Exemple de code
    st.markdown("### 💻 Implémentation Python")
    st.code("""
def merge_sort(arr):
    if len(arr) > 1:
        # Diviser
        mid = len(arr) // 2
        left = arr[:mid]
        right = arr[mid:]
        
        # Régner (récursion)
        merge_sort(left)
        merge_sort(right)
        
        # Combiner (fusion)
        i = j = k = 0
        while i < len(left) and j < len(right):
            if left[i] <= right[j]:
                arr[k] = left[i]
                i += 1
            else:
                arr[k] = right[j]
                j += 1
            k += 1
        
        # Copier les éléments restants
        while i < len(left):
            arr[k] = left[i]
            i += 1
            k += 1
        
        while j < len(right):
            arr[k] = right[j]
            j += 1
            k += 1
    """, language="python")

# =============================================================================
# TP3 Main Function
# =============================================================================

def show_tp3():
    st.markdown(
        "<h2 style='color: #1f77b4;'>TP3: Algorithmes de Tri - Tri Fusion</h2>",
        unsafe_allow_html=True,
    )

    # Navigation principale
    st.markdown("### 🎯 Choisir le mode d'exploration")

    mode = st.radio(
        "Sélectionnez le mode:",
        ["Tri Interactif", "Analyse de Performance", "Théorie et Explications"],
        horizontal=True,
    )

    st.markdown("---")

    if mode == "Tri Interactif":
        show_interactive_sorting()
    elif mode == "Analyse de Performance":
        show_performance_analysis()
    else:
        show_educational_content()

def show_interactive_sorting():
    """
    Affiche l'interface de tri interactif
    """
    st.subheader("🔄 Tri Interactif par Fusion")

    col1, col2 = st.columns([1, 1])

    with col1:
        st.write("### 📊 Configuration du Tri")

        # Choix du type d'entrée
        input_type = st.radio(
            "Type d'entrée:",
            ["Tableau personnalisé", "Exemples prédéfinis"],
            key="input_type",
        )

        if input_type == "Tableau personnalisé":
            array_input = st.text_input(
                "Entrez les valeurs (séparées par des espaces):",
                placeholder="5 2 8 1 9 3",
                key="custom_array",
            )

            if array_input.strip():
                try:
                    original_array = [
                        int(x.strip()) for x in array_input.split() if x.strip()
                    ]
                    if len(original_array) > 20:
                        st.warning(
                            "⚠️ Pour une meilleure visualisation, utilisez moins de 20 éléments"
                        )
                except ValueError:
                    st.error("❌ Veuillez entrer des nombres entiers valides")
                    original_array = []
            else:
                original_array = []

        else:
            # Exemples prédéfinis
            predefined_cases = {
                "Petit tableau désordonné": [5, 2, 8, 1, 9, 3],
                "Tableau trié": [1, 2, 3, 4, 5, 6],
                "Tableau inversé": [6, 5, 4, 3, 2, 1],
                "Avec doublons": [3, 7, 2, 3, 1, 7, 4],
                "Grand tableau": [random.randint(1, 50) for _ in range(15)],
            }

            selected_case = st.selectbox(
                "Choisir un exemple:", list(predefined_cases.keys())
            )

            original_array = predefined_cases[selected_case]
            st.info(f"Tableau sélectionné: {original_array}")

        # Options de visualisation
        show_steps = st.checkbox("Afficher toutes les étapes détaillées", value=True)

        if st.button("🔍 Lancer le Tri", type="primary", use_container_width=True):
            if original_array:
                with st.spinner("Tri en cours..."):
                    # Copie du tableau pour le tri
                    steps = []
                    descriptions = []

                    # Mesurer le temps d'exécution
                    start_time = time.time()
                    
                    if show_steps:
                        # Tri avec enregistrement des étapes
                        sorted_array = merge_sort_wrapper(original_array, steps, descriptions)
                    else:
                        # Tri simple
                        sorted_array = merge_sort_wrapper(original_array)
                        steps = [original_array.copy(), sorted_array.copy()]
                        descriptions = ["Tableau original", "Tableau trié"]

                    end_time = time.time()
                    execution_time = end_time - start_time

                with col2:
                    st.write("### 📈 Résultats du Tri")

                    # Affichage des résultats
                    st.success(f"✅ Tri terminé en {execution_time:.6f} secondes")

                    col_result1, col_result2 = st.columns(2)
                    with col_result1:
                        st.info(f"**Tableau original:**\n{original_array}")
                    with col_result2:
                        st.info(f"**Tableau trié:**\n{sorted_array}")

                    # Vérification du tri
                    is_sorted = all(sorted_array[i] <= sorted_array[i+1] for i in range(len(sorted_array)-1))
                    st.success(f"✅ Tableau correctement trié: {is_sorted}")

                    # Visualisation comparaison
                    if not show_steps or len(steps) <= 2:
                        fig_comparison = visualize_comparison(
                            original_array, sorted_array, execution_time
                        )
                        st.pyplot(fig_comparison)
                        plt.close(fig_comparison)
                    else:
                        # Visualisation étapes détaillées
                        st.write("### 🔍 Étapes Détaillées du Tri")
                        fig_steps = visualize_sorting_steps(
                            steps, descriptions, "Étapes du Tri Fusion"
                        )
                        if fig_steps:
                            st.pyplot(fig_steps)
                            plt.close(fig_steps)

                        # Afficher les étapes sous forme de tableau
                        st.write("#### 📋 Détail des Étapes")
                        for i, (step, desc) in enumerate(zip(steps, descriptions)):
                            with st.expander(f"Étape {i+1}: {desc}"):
                                st.write(f"Tableau: {step}")

            else:
                st.warning("⚠️ Veuillez entrer un tableau valide")

def show_performance_analysis():
    """
    Affiche l'analyse de performance
    """
    st.subheader("📊 Analyse de Performance")

    st.write(
        """
    Cette section analyse les performances du tri fusion sur différentes tailles de tableaux.
    L'algorithme a une complexité théorique de **O(n log n)**.
    """
    )

    if st.button("🚀 Lancer l'Analyse de Performance", type="primary"):
        with st.spinner("Analyse en cours... Cela peut prendre quelques secondes"):
            sizes, times = analyze_performance()

            # Graphique de performance
            fig_perf = plot_performance(sizes, times)
            st.pyplot(fig_perf)
            plt.close(fig_perf)

            # Tableau des résultats
            st.write("### 📋 Résultats Détaillés")
            results_data = {
                "Taille du tableau": sizes,
                "Temps (secondes)": [f"{t:.6f}" for t in times],
            }
            st.table(results_data)

            # Analyse des cas de test
            st.write("### 🧪 Tests sur Différents Cas")
            test_cases = generate_test_cases()

            for case_name, test_array in test_cases.items():
                col_test1, col_test2, col_test3 = st.columns([2, 2, 1])

                with col_test1:
                    st.write(f"**{case_name}**")
                    st.write(f"Original: {test_array}")

                # Mesurer le temps pour ce cas
                start_time = time.time()
                sorted_array = merge_sort_wrapper(test_array.copy())
                end_time = time.time()
                test_time = end_time - start_time

                with col_test2:
                    st.write(f"Trié: {sorted_array}")

                with col_test3:
                    st.metric("Temps", f"{test_time:.6f}s")

            # Analyse de complexité
            st.write("### 📈 Analyse de Complexité")
            st.markdown("""
            **Complexité du Tri Fusion:**
            - **Temps**: O(n log n) dans tous les cas (meilleur, moyen, pire)
            - **Espace**: O(n) pour le tableau temporaire
            
            **Explication:**
            - Chaque division crée O(log n) niveaux
            - Chaque niveau nécessite O(n) opérations de fusion
            - Total: O(n) × O(log n) = O(n log n)
            """)

# =============================================================================
# Integration with Main App
# =============================================================================

# Note: Pour intégrer avec votre app principale, ajoutez dans tp_algo_app.py:
# from tp3_heap_sort import show_tp3
# puis dans la navigation: elif selected_tp == "TP3": show_tp3()