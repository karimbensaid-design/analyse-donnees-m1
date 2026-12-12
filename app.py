
import os
import streamlit as st
import pandas as pd
import numpy as np
from scipy import stats
import statsmodels.api as sm
from statsmodels.formula.api import ols
import matplotlib.pyplot as plt

st.set_page_config(page_title="Analyse de Données - M1", page_icon="🧫", layout="wide")

st.title("🧫 Analyse de Données en Biologie")
st.caption("Master 1 Microbiologie Appliquée | Université A. Mira-Béjaïa | Semestre 01 (UEM)")

c1, c2, c3, c4 = st.columns(4)
c1.metric("Crédit / Coeff", "06 / 03")
c2.metric("Volume Horaire", "3h Cours + 1h30 TP")
c3.metric("Évaluation", "60% Exam | 40% CC")
c4.metric("Langage TP", "R (Base & Stats)")
st.divider()

tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "📚 Programme", "📂 Supports (Cours/TD/TP)", "📊 Labo Interactif", "📝 Quiz Salle", "🔐 Espace Enseignant"
])

with tab1:
    st.subheader("Contenu officiel de la matière")
    col_cours, col_tp = st.columns(2)
    with col_cours:
        st.markdown("### 📖 Cours Magistral")
        chapitres = [
            "Chapitre 1 : Notions fondamentales sur les tests d'hypothèse --fait--",
            "Chapitre 2 : Tests usuels (Student, Mann-Whitney, Khi-deux)--fait--",
            "Chapitre 3 : Analyse de la variance (ANOVA 1 & 2 facteurs, interaction) --fait--",
            "Chapitre 4 : Analyse de la régression (linéaire simple, multiple, logistique) --fait--",
            "Chapitre 5 : Analyses multivariées (Notions générales, ACP)"
        ]
        for i, chap in enumerate(chapitres, 1):
            st.checkbox(chap, key=f"chap_{i}")
    with col_tp:
        st.markdown("### 💻 Travaux Pratiques (Logiciel R)")
        tps = [
            "TP 1 : Prise en main du logiciel R et de l'environnement --fait--",
            "TP 2 : Création de données : vecteurs, variables et data.frames --fait--",
            "TP 3 : Importation d'une base de données externe (Excel, CSV) --fait--",
            "TP 4 : Description de données (résumés numériques et graphiques)--fait--",
            "TP 5 : Analyse de données (tests statistiques et modélisation)--fait--"
        ]
        for i, tp in enumerate(tps, 1):
            st.checkbox(tp, key=f"tp_{i}")

def afficher_fichiers_dossier(chemin_dossier, cle_prefix):
    """Affiche les boutons de téléchargement pour un sous-dossier donné."""
    if os.path.exists(chemin_dossier) and os.listdir(chemin_dossier):
        for nom_fichier in sorted(os.listdir(chemin_dossier)):
            chemin = os.path.join(chemin_dossier, nom_fichier)
            if os.path.isfile(chemin):
                with open(chemin, "rb") as f:
                    st.download_button(
                        f"📄 Télécharger : {nom_fichier}",
                        f.read(),
                        file_name=nom_fichier,
                        key=f"{cle_prefix}_{nom_fichier}",
                        use_container_width=True
                    )
    else:
        st.info(f"📂 Aucun fichier déposé dans `{chemin_dossier}/` pour le moment.")

with tab2:
    st.subheader("Ressources pédagogiques (Cours, TD & TP)")
    
    # Création de 3 sous-onglets distincts
    sub_cours, sub_td, sub_tp = st.tabs(["📖 Cours Magistraux", "✏️ Travaux Dirigés (TD)", "💻 Travaux Pratiques (TP)"])

    # --- 1. SOUS-ONGLET COURS ---
    with sub_cours:
        c_liens, c_fichiers = st.columns([1.1, 1])
        with c_liens:
            st.markdown("### 🌐 Supports de cours en ligne")
            liens_cours = [
                {"titre": "ANOVA à 2 facteurs", "url": "https://karimbensaid-design.github.io/anova2_avec-_R/anova2_cours.html"},
                {"titre": "ANOVA 2 facteurs avec répétition (Interaction)", "url": "https://karimbensaid-design.github.io/anova2_interaction/anova2_avec_rep_formulaire.html"},
                {"titre": "Régression linéaire simple", "url": "https://karimbensaid-design.github.io/reg-simple/reg_simple2.html"},
                {"titre": "Régression multiple", "url": "https://karimbensaid-design.github.io/regression-multiple/reg-multiple.html"},
                {"titre": "Régression logistique", "url": "https://karimbensaid-design.github.io/regression-logistique/reg-log3.html"},
            ]
            for item in liens_cours:
                with st.container(border=True):
                    st.markdown(f"**📖 {item['titre']}**")
                    st.link_button("🔗 Ouvrir le cours", item["url"], use_container_width=True)
        with c_fichiers:
            st.markdown("### 📥 Polycopiés & PDF")
            afficher_fichiers_dossier("supports/cours", "dl_cours")

    # --- 2. SOUS-ONGLET TD ---
    with sub_td:
        td_liens, td_fichiers = st.columns([1.1, 1])
        with td_liens:
            st.markdown("### 🌐 Archives & Feuilles de calcul")
            liens_td = [
                {"titre": "Google Drive — Archives Cours & TD", "url": "https://docs.google.com/spreadsheets/d/1e6Y3dCDSsxNuheOnxkZTD2nrLPBZQMtnlY3LltQ3Xr8/edit?usp=sharing"},
            ]
            for item in liens_td:
                with st.container(border=True):
                    st.markdown(f"**✏️ {item['titre']}**")
                    st.link_button("🔗 Accéder au Drive", item["url"], use_container_width=True)
        with td_fichiers:
            st.markdown("### 📥 Séries de TD & Corrigés (PDF)")
            afficher_fichiers_dossier("supports/td", "dl_td")

    # --- 3. SOUS-ONGLET TP ---
    with sub_tp:
        tp_liens, tp_fichiers = st.columns([1.1, 1])
        with tp_liens:
            st.markdown("### 🌐 Notebooks & Exercices R interactifs")
            liens_tp = [
                {"cat": "Google Colab", "titre": "TP Statistique descriptive (R Base)", "url": "https://colab.research.google.com/drive/1FX-Aq5Y8FsgsHp087Fukujl3qaxXmVdz?usp=sharing"},
                {"cat": "Quarto Live", "titre": "TP3 : Importation de données en R", "url": "https://karimbensaid-design.github.io/tp3_import_data/tp3_import_data.html"},
            ]
            for item in liens_tp:
                with st.container(border=True):
                    st.markdown(f"**💻 [{item['cat']}] {item['titre']}**")
                    st.link_button("🔗 Lancer le TP en ligne", item["url"], use_container_width=True)
        with tp_fichiers:
            st.markdown("### 📥 Scripts `.R` & Jeux de données (`.csv`, `.xlsx`)")
            afficher_fichiers_dossier("supports/tp", "dl_tp")
            
with tab3:
    mode_labo = st.radio("Démonstration :", ["1. Test de Student", "2. ANOVA 2 facteurs & Interaction"], horizontal=True)
    st.divider()
    if "Student" in mode_labo:
        c1, c2, c3 = st.columns(3)
        n_ech = c1.slider("n par groupe", 5, 50, 15)
        diff_moy = c2.slider("Différence DO600", 0.0, 1.0, 0.25, 0.05)
        ecart_type = c3.slider("Écart-type", 0.05, 0.6, 0.20, 0.05)
        np.random.seed(42)
        temoin = np.round(np.random.normal(1.20, ecart_type, n_ech), 3)
        traite = np.round(np.random.normal(1.20 + diff_moy, ecart_type, n_ech), 3)
        t_stat, p_val = stats.ttest_ind(traite, temoin, equal_var=False)
        col_res, col_code = st.columns([1.2, 1])
        with col_res:
            fig, ax = plt.subplots(figsize=(6, 3.5))
            ax.boxplot([temoin, traite], tick_labels=["Témoin", "Enrichi"], patch_artist=True, boxprops=dict(facecolor="#D0E8F2"))

            ax.set_title(f"Student : t = {t_stat:.2f} | p = {p_val:.4f}")
            st.pyplot(fig)
        with col_code:
            st.code(f"t.test(traite, temoin) # p = {p_val:.4f}", language="r")
    else:
        p1, p2, p3 = st.columns(3)
        e_temp = p1.slider("Effet Température", 0.0, 2.0, 0.8, 0.1)
        e_mil = p2.slider("Effet Milieu", 0.0, 2.0, 0.6, 0.1)
        e_int = p3.slider("Interaction", -1.5, 2.0, 1.0, 0.1)
        np.random.seed(123)
        df_anova = pd.DataFrame({
            "Croissance": np.concatenate([
                np.random.normal(2.0, 0.25, 8), np.random.normal(2.0 + e_temp, 0.25, 8),
                np.random.normal(2.0 + e_mil, 0.25, 8), np.random.normal(2.0 + e_temp + e_mil + e_int, 0.25, 8)
            ]),
            "Temperature": ["25°C"]*8 + ["37°C"]*8 + ["25°C"]*8 + ["37°C"]*8,
            "Milieu": ["Standard"]*16 + ["Enrichi"]*16
        })
        table_anova = sm.stats.anova_lm(ols("Croissance ~ C(Temperature) * C(Milieu)", data=df_anova).fit(), typ=2)
        col_g, col_t = st.columns([1.1, 1.2])
        with col_g:
            fig2, ax2 = plt.subplots(figsize=(5.5, 3.8))
            moy = df_anova.groupby(["Temperature", "Milieu"])["Croissance"].mean().unstack()
            ax2.plot(["25°C", "37°C"], moy["Standard"], marker="o", label="Standard")
            ax2.plot(["25°C", "37°C"], moy["Enrichi"], marker="s", label="Enrichi")
            ax2.legend()
            st.pyplot(fig2)
        with col_t:
            st.dataframe(table_anova.style.format("{:.4f}"), use_container_width=True)
    else:
            st.info("📂 Déposez vos fichiers PDF, `.R` ou `.csv` dans le dossier `supports/` pour les afficher ici.")




with tab4:
    st.subheader("Questions d'interprétation (Contexte Microbiologie)")
    st.info("💡 Lisez l'énoncé affiché et rédigez votre interprétation biologique sur votre feuille.")
    q = st.selectbox("Exercice :", ["Exercice 1 : Antibiogramme (Student)", "Exercice 2 : Enzyme (ANOVA 2 facteurs)"])
    if "Exercice 1" in q:
        st.markdown("**Sortie R** : `t = -2.45, df = 21.8, p-value = 0.0227`. Formulez $H_0$, $H_1$ et votre conclusion biologique ($\\alpha = 5\\%$).")
        if st.toggle("👁️ Afficher le corrigé"):
            st.success("Rejet de $H_0$ ($p = 0.0227 < 0.05$) : différence significative d'activité antibactérienne sur *S. aureus*.")
    else:
        st.markdown("**Résultat** : Interaction `Température:pH` significative ($p = 0.003$). Pourquoi ne pas interpréter les effets principaux seuls ?")
        if st.toggle("👁️ Afficher le corrigé"):
            st.success("L'effet de la température dépend du pH : il faut comparer les combinaisons (test post-hoc de Tukey).")

with tab5:
    st.subheader("Suivi des étudiants et calcul des moyennes")
    mdp = st.text_input("Mot de passe enseignant :", type="password")
    if mdp == "microbio2026":
        f_csv = st.file_uploader("Importer CSV étudiants", type=["csv"])
        sep = st.radio("Séparateur :", [";", ","], horizontal=True)
        df_etud = pd.read_csv(f_csv, sep=sep) if f_csv else pd.DataFrame({
            "Matricule": ["2026001", "2026002"], "Nom": ["Boussalah", "Saouli"],
            "Note_CC": [14.5, 16.0], "Note_Exam": [13.0, 15.5]
        })
        df_ed = st.data_editor(df_etud, num_rows="dynamic", use_container_width=True)
        cols = list(df_ed.columns)
        c1, c2 = st.columns(2)
        col_cc = c1.selectbox("Colonne CC (40%) :", cols, index=0)
        col_ex = c2.selectbox("Colonne Examen (60%) :", cols, index=min(1, len(cols)-1))
        if st.button("🧮 Calculer les moyennes"):
            cc = pd.to_numeric(df_ed[col_cc].astype(str).str.replace(",", "."), errors="coerce").fillna(0)
            ex = pd.to_numeric(df_ed[col_ex].astype(str).str.replace(",", "."), errors="coerce").fillna(0)
            df_ed["Moyenne"] = np.round(0.4 * cc + 0.6 * ex, 2)
            df_ed["Statut"] = np.where(df_ed["Moyenne"] >= 10, "Admis", "Ajourné")
            st.dataframe(df_ed, use_container_width=True)
            st.download_button("📥 Exporter PV (CSV)", df_ed.to_csv(index=False, sep=";").encode("utf-8-sig"), "PV_M1.csv")
    elif mdp != "":
        st.error("Mot de passe incorrect.")



