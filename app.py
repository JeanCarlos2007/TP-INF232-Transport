import streamlit as st
import pandas as pd
import plotly.express as px
from streamlit_gsheets import GSheetsConnection

# 1. Configuration de la page
st.set_page_config(
    page_title="Analyse Transport INF 232",
    page_icon="📊",
    layout="wide"
)

# 2. Connexion à la base de données Google Sheets
conn = st.connection("gsheets", type=GSheetsConnection)

# 3. Titre principal
st.markdown(
    "<h1 style='text-align: center;'>🚗 Étude de l'impact des transports</h1>",
    unsafe_allow_html=True
)
st.markdown(
    "<h3 style='text-align: center; color: gray;'>Application de collecte et d'analyse descriptive - TP INF 232</h3>",
    unsafe_allow_html=True
)
st.markdown("<br>", unsafe_allow_html=True)

# --- CSS PERSONNALISÉ POUR CENTRER LES ONGLETS ---
st.markdown("""
    <style>
    div[data-testid="stTabs"] div[data-baseweb="tab-list"] {
        justify-content: center;
    }
    </style>
""", unsafe_allow_html=True)

# --- FONCTIONS UTILES ---
def classer_stress(valeur):
    if valeur <= 3:
        return "Faible"
    elif valeur <= 6:
        return "Moyen"
    else:
        return "Élevé"


def afficher_correlation(correlation):
    if pd.isna(correlation):
        st.info("Interprétation : la corrélation ne peut pas encore être calculée correctement. Il faut plus de données variées.")
    elif correlation > 0.5:
        st.info("Interprétation : plus le temps de trajet augmente, plus le niveau de stress semble augmenter fortement.")
    elif correlation > 0.2:
        st.info("Interprétation : il existe une relation positive modérée entre le temps de trajet et le stress.")
    elif correlation > -0.2:
        st.info("Interprétation : la relation entre le temps de trajet et le stress est faible ou presque inexistante.")
    else:
        st.info("Interprétation : les données montrent une relation inverse entre le temps de trajet et le stress.")


# --- CRÉATION DES ONGLETS ---
tab1, tab2 = st.tabs(["📝 Formulaire de collecte", "📊 Tableau de bord analytique"])


# =========================
# ONGLET 1 : FORMULAIRE
# =========================
with tab1:
    st.subheader("Renseignez vos informations quotidiennes")

    universites_par_region = {
        "Adamaoua": [
            "Université de Ngaoundéré",
            "ISSTMADD",
            "Sanda Institut Supérieur de Management"
        ],

        "Centre": [
            "Université de Yaoundé I (Ngoa-Ekellé)",
            "Université de Yaoundé II (Soa)",
            "Institut Universitaire SIANTOU",
            "Institut Supérieur de Technologie Appliquée et de Gestion (ISTAG)",
            "Institut Universitaire Saint Jean",
            "UCAC",
            "Institut Universitaire Paris Santé",
            "Institut Universitaire MATAMFEN",
            "Institut Supérieur Polytechnique les Armandins",
            "Institut Universitaire Catholique Sainte Thérèse de Yaoundé (INUCASTY)",
            "Ecole Nationale Supérieure Polytechnique de Yaoundé",
            "Institut Universitaire Protestant de Yaoundé",
            "Institut Prépavogt",
            "Autre"
        ],

        "Est": [
            "Université de Bertoua",
            "Institut Supérieur d’Agronomie",
            "Institut Universitaire Catholique de Bertoua"
        ],

        "Extrême-Nord": [
            "Université de Maroua",
            "Ecole Nationale Supérieure Polytechnique de Maroua",
            "Institut Supérieur des Techniques Appliquées et de Management",
            "Institut Supérieur Walya"
        ],

        "Littoral": [
            "Université de Douala",
            "Access-HIPS",
            "Ecole Supérieure des Sciences et Techniques",
            "Douala Higher Institute of Technology",
            "Higher Institute of Business",
            "Institut Universitaire de la Côte (IUC)",
            "Institut Universitaire du Golfe de Guinée",
            "IHES-SITG",
            "ISSTSM",
            "Institut panafricain pour le Développement",
            "Ecole Nationale Supérieure Polytechnique de Douala",
            "Ecole Internationale Paramédicale",
            "ISCM",
            "ISTG-AC",
            "ISTAMA",
            "Autre"
        ],

        "Nord": [
            "Université de Garoua",
            "Institut Supérieur Septentrion Informatique",
            "Institut Supérieur Fondation MAMADOU BAKO",
            "Institut Supérieur Industriel et Commercial de Garoua",
            "Institut Supérieur Yérima DEWA",
            "Autre"
        ],

        "Nord-Ouest": [
            "Université de Bamenda",
            "Ecole Nationale Supérieure Polytechnique de Bamenda",
            "Bamenda University Institute of Science and Technology",
            "Catholic University Institute of Bamenda",
            "Havard Higher Institute of Science and Technology",
            "National Polytechnic University Institute",
            "Pauls’s Computer Higher Institute of Technology",
            "Pyramid Higher Institute of Professional Studies",
            "Saint Louis Higher Institute of Health and Biomedical Sciences",
            "ST Jude’s Higher Institute of Nursing and Biomedical",
            "Autre"
        ],

        "Sud": [
            "Université d'Ebolowa",
            "Institut Catholique Bonneau d’Ebolowa",
            "Institut Privé des Sciences de la Santé de Sangmelima",
            "Institut Supérieur Camille Chazeaud",
            "ISEMIT",
            "Institut Supérieur des Technologies de l’Information et de la Communication",
            "Institut Supérieur Protestant des Sciences et de Technologie d’Elat",
            "Institut Universitaire Privé Laïc de L’Equateur",
            "Autre"
        ],

        "Sud-Ouest": [
            "Université de Buea",
            "Access Higher Institute of Professional Studies",
            "Biaka University Institute of Buea",
            "Buea Polytechnic",
            "Catholic University Institute of Buea",
            "Catholic University Institute of Mamfe",
            "CHIC",
            "CHITECHMA",
            "EHIMBS",
            "FOMIC Polytechnic",
            "Higher Institute of Applied Medical Sciences Buea",
            "Higher Institute of Management Studies",
            "PAID",
            "Landmark Higher Institute",
            "RAPHIHK",
            "SMU Higher Institute",
            "SHIBAT",
            "Autre"
        ],

        "Ouest": [
            "Université de Dschang",
            "Institut Catholique de Bafoussam",
            "Institut Supérieur des Sciences et de Technologie de Bangangté",
            "Institut Supérieur de Bafang",
            "Institut Supérieur de Management et des Technologies Appliquées",
            "Institut Supérieur des Sciences de la Santé de Bangangté",
            "Institut Supérieur des Techniques Industrielles et Commerciales",
            "Institut Supérieur Islamique de Foumban",
            "Institut Supérieur Polytechnique de Bansoa",
            "Autre"
        ],

        "Autre Région": ["Autre"]
    }

    region = st.selectbox("Région d'étude :", list(universites_par_region.keys()))
    universite = st.selectbox("Université :", universites_par_region[region])

    transport = st.selectbox(
        "Moyen de transport principal :",
        [
            "Taxi",
            "Moto-taxi (Benskin)",
            "Bus universitaire",
            "Marche à pied",
            "Véhicule personnel",
            "Covoiturage"
        ]
    )

    temps = st.slider("Temps de trajet aller simple (min) :", 5, 180, 30, 5)

    cout = st.number_input(
        "Coût moyen du trajet par jour (FCFA) :",
        min_value=0,
        max_value=20000,
        value=500,
        step=100
    )

    stress = st.select_slider(
        "Niveau de stress lié au trajet :",
        options=range(1, 11),
        value=5
    )

    col_vide1, col_bouton, col_vide2 = st.columns([1, 1, 1])

    with col_bouton:
        submit = st.button("Enregistrer ma réponse", use_container_width=True)

    if submit:
        try:
            nouvelle_ligne = pd.DataFrame([{
                "Region": region,
                "Universite": universite,
                "Transport": transport,
                "Temps": temps,
                "Cout": cout,
                "Stress": stress
            }])

            existantes = conn.read(ttl=0)

            if existantes.empty:
                df_final = nouvelle_ligne
            else:
                df_final = pd.concat([existantes, nouvelle_ligne], ignore_index=True)

            conn.update(data=df_final)

            st.success("✅ Données enregistrées avec succès !")
            st.balloons()

        except Exception as e:
            st.error(f"Erreur : {e}")


# =========================
# ONGLET 2 : ANALYSE
# =========================
with tab2:
    st.subheader("Analyse descriptive des données récoltées")

    df = conn.read(ttl=0)

    if df.empty or len(df) < 2:
        st.warning("⚠️ Renseignez au moins deux réponses dans le formulaire pour pouvoir calculer les statistiques.")
    else:
        # Sécurisation des colonnes numériques
        df["Temps"] = pd.to_numeric(df["Temps"], errors="coerce")
        df["Stress"] = pd.to_numeric(df["Stress"], errors="coerce")

        if "Cout" not in df.columns:
            df["Cout"] = 0

        df["Cout"] = pd.to_numeric(df["Cout"], errors="coerce").fillna(0)

        df = df.dropna(subset=["Temps", "Stress"])

        # Classification du stress
        df["Niveau_Stress"] = df["Stress"].apply(classer_stress)

        # =========================
        # FILTRES DYNAMIQUES
        # =========================
        st.markdown("### 🔎 Filtres d'analyse")

        f1, f2, f3 = st.columns(3)

        with f1:
            regions_selectionnees = st.multiselect(
                "Filtrer par région :",
                options=sorted(df["Region"].dropna().unique()),
                default=sorted(df["Region"].dropna().unique())
            )

        with f2:
            transports_selectionnes = st.multiselect(
                "Filtrer par moyen de transport :",
                options=sorted(df["Transport"].dropna().unique()),
                default=sorted(df["Transport"].dropna().unique())
            )

        with f3:
            universites_selectionnees = st.multiselect(
                "Filtrer par université :",
                options=sorted(df["Universite"].dropna().unique()),
                default=sorted(df["Universite"].dropna().unique())
            )

        df_filtre = df[
            (df["Region"].isin(regions_selectionnees)) &
            (df["Transport"].isin(transports_selectionnes)) &
            (df["Universite"].isin(universites_selectionnees))
        ]

        if df_filtre.empty:
            st.warning("Aucune donnée ne correspond aux filtres sélectionnés.")
            st.stop()

        st.divider()

        # =========================
        # KPI
        # =========================
        st.markdown("### 📌 Indicateurs clés")

        m1, m2, m3, m4 = st.columns(4)

        m1.metric("Total Participants", len(df_filtre))
        m2.metric("Temps moyen", f"{round(df_filtre['Temps'].mean(), 1)} min")
        m3.metric("Stress moyen", f"{round(df_filtre['Stress'].mean(), 1)} / 10")
        m4.metric("Coût moyen", f"{round(df_filtre['Cout'].mean(), 0)} FCFA")

        st.divider()

        # =========================
        # CORRÉLATION
        # =========================
        st.markdown("### 🔗 Corrélation entre temps de trajet et stress")

        if df_filtre["Temps"].nunique() > 1 and df_filtre["Stress"].nunique() > 1:
            correlation = df_filtre["Temps"].corr(df_filtre["Stress"])
        else:
            correlation = float("nan")

        st.metric(
            "Corrélation Temps de trajet / Stress",
            "Non calculable" if pd.isna(correlation) else round(correlation, 2)
        )

        afficher_correlation(correlation)

        st.divider()

        # =========================
        # STATISTIQUES DESCRIPTIVES
        # =========================
        st.markdown("### 🧮 Statistiques Descriptives Détaillées")

        iqr_temps = df_filtre["Temps"].quantile(0.75) - df_filtre["Temps"].quantile(0.25)
        iqr_stress = df_filtre["Stress"].quantile(0.75) - df_filtre["Stress"].quantile(0.25)
        iqr_cout = df_filtre["Cout"].quantile(0.75) - df_filtre["Cout"].quantile(0.25)

        stats_dict = {
            "Indicateur Statistique": [
                "Nombre de réponses",
                "Moyenne",
                "Mode",
                "Médiane",
                "Minimum",
                "Maximum",
                "Variance",
                "Écart-type",
                "Écart Interquartile",
            ],
            "Temps de trajet (min)": [
                len(df_filtre),
                round(df_filtre["Temps"].mean(), 2),
                df_filtre["Temps"].mode()[0],
                df_filtre["Temps"].median(),
                df_filtre["Temps"].min(),
                df_filtre["Temps"].max(),
                round(df_filtre["Temps"].var(), 2),
                round(df_filtre["Temps"].std(), 2),
                round(iqr_temps, 2),
            ],
            "Coût du transport (FCFA)": [
                len(df_filtre),
                round(df_filtre["Cout"].mean(), 2),
                df_filtre["Cout"].mode()[0],
                df_filtre["Cout"].median(),
                df_filtre["Cout"].min(),
                df_filtre["Cout"].max(),
                round(df_filtre["Cout"].var(), 2),
                round(df_filtre["Cout"].std(), 2),
                round(iqr_cout, 2),
            ],
            "Niveau de Stress (1-10)": [
                len(df_filtre),
                round(df_filtre["Stress"].mean(), 2),
                df_filtre["Stress"].mode()[0],
                df_filtre["Stress"].median(),
                df_filtre["Stress"].min(),
                df_filtre["Stress"].max(),
                round(df_filtre["Stress"].var(), 2),
                round(df_filtre["Stress"].std(), 2),
                round(iqr_stress, 2),
            ]
        }

        df_stats = pd.DataFrame(stats_dict)
        st.dataframe(df_stats, hide_index=True, use_container_width=True)

        st.divider()

        # =========================
        # SITUATIONS CRITIQUES
        # =========================
        st.markdown("### 🚨 Situations les plus critiques")

        col1, col2, col3 = st.columns(3)

        with col1:
            ligne_stress_max = df_filtre.loc[df_filtre["Stress"].idxmax()]
            st.warning(
                f"Stress maximal : {ligne_stress_max['Stress']}/10 avec "
                f"{ligne_stress_max['Transport']} pour un trajet de "
                f"{ligne_stress_max['Temps']} minutes."
            )

        with col2:
            ligne_temps_max = df_filtre.loc[df_filtre["Temps"].idxmax()]
            st.warning(
                f"Trajet le plus long : {ligne_temps_max['Temps']} minutes avec "
                f"{ligne_temps_max['Transport']} vers {ligne_temps_max['Universite']}."
            )

        with col3:
            ligne_cout_max = df_filtre.loc[df_filtre["Cout"].idxmax()]
            st.warning(
                f"Coût le plus élevé : {ligne_cout_max['Cout']} FCFA avec "
                f"{ligne_cout_max['Transport']} vers {ligne_cout_max['Universite']}."
            )

        st.divider()

        # =========================
        # GRAPHIQUES
        # =========================
        st.markdown("### 📈 Visualisations Graphiques")

        c1, c2 = st.columns(2)

        with c1:
            st.write("**Répartition des moyens de transport**")
            fig_pie = px.pie(
                df_filtre,
                names="Transport",
                color_discrete_sequence=px.colors.sequential.RdBu
            )
            st.plotly_chart(fig_pie, use_container_width=True)

        with c2:
            st.write("**Stress moyen par moyen de transport**")
            stress_moy = df_filtre.groupby("Transport")["Stress"].mean().reset_index()

            fig_bar = px.bar(
                stress_moy,
                x="Transport",
                y="Stress",
                color="Stress",
                color_continuous_scale="Reds",
                labels={
                    "Transport": "Moyen de transport",
                    "Stress": "Niveau de stress"
                    }
            )

            fig_bar.update_yaxes(
                range=[0, 10],
                tickmode="linear",
                tick0=0,
                dtick=1,
                title_text="Niveau de stress"
            )

            fig_bar.update_xaxes(
                title_text="Moyen de transport"
            )

            st.plotly_chart(fig_bar, use_container_width=True)

        c3, c4 = st.columns(2)

        with c3:
            st.write("**Coût moyen par moyen de transport**")
            cout_moyen = df_filtre.groupby("Transport")["Cout"].mean().reset_index()

            fig_cout = px.bar(
                cout_moyen,
                x="Transport",
                y="Cout",
                color="Cout",
                title="Coût moyen du transport selon le moyen utilisé",
                labels={
                    "Transport": "Moyen de transport",
                    "Cout": "Coût moyen en FCFA"
                }
            )
            st.plotly_chart(fig_cout, use_container_width=True)

        with c4:
            st.write("**Répartition des niveaux de stress**")

            fig_stress_niveau = px.histogram(
                df_filtre,
                x="Niveau_Stress",
                color="Niveau_Stress",
                title="Répartition des étudiants selon le niveau de stress",
                labels={
                "Niveau_Stress": "Niveau de stress"
                }
            )

            fig_stress_niveau.update_yaxes(
                title_text="Nombre d'étudiants"
            )

            fig_stress_niveau.update_xaxes(
                title_text="Niveau de stress"
            )

            st.plotly_chart(fig_stress_niveau, use_container_width=True)

        st.write("**Évolution du stress selon le temps de trajet**")

        fig_scatter = px.scatter(
            df_filtre,
            x="Temps",
            y="Stress",
            color="Transport",
            size="Temps",
            hover_data=["Universite", "Cout"],
            labels={
                "Temps": "Temps de trajet",
                "Stress": "Stress",
                "Cout": "Coût du trajet"
            }
        )

        fig_scatter.update_yaxes(
            range=[0, 10.9],
            tickmode="linear",
            tick0=0,
            dtick=1,
            title_text="Niveau de stress"
        )

        fig_scatter.update_xaxes(
            title_text="Temps de trajet"
        )

        fig_scatter.update_layout(
            autosize=True,
            height=500
        )

        st.plotly_chart(fig_scatter, use_container_width=True)

        st.divider()

        # =========================
        # TABLEAUX CROISÉS
        # =========================
        st.markdown("### 📌 Tableaux croisés")

        col_tab1, col_tab2 = st.columns(2)

        with col_tab1:
            st.write("**Moyen de transport × Niveau de stress**")

            tableau_croise_stress = pd.crosstab(
                df_filtre["Transport"],
                df_filtre["Niveau_Stress"]
            )

            st.dataframe(tableau_croise_stress, use_container_width=True)

        with col_tab2:
            st.write("**Région × Moyen de transport**")

            tableau_croise_region = pd.crosstab(
                df_filtre["Region"],
                df_filtre["Transport"]
            )

            st.dataframe(tableau_croise_region, use_container_width=True)

        st.divider()

        # =========================
        # CONCLUSION AUTOMATIQUE
        # =========================
        st.markdown("### 🧾 Conclusion automatique")

        transport_plus_utilise = df_filtre["Transport"].mode()[0]
        temps_moyen = round(df_filtre["Temps"].mean(), 1)
        stress_moyen = round(df_filtre["Stress"].mean(), 1)
        cout_moyen_global = round(df_filtre["Cout"].mean(), 0)

        st.success(
            f"D'après les données collectées, le moyen de transport le plus utilisé est "
            f"'{transport_plus_utilise}'. Le temps moyen de trajet est de {temps_moyen} minutes, "
            f"le coût moyen journalier est de {cout_moyen_global} FCFA et le niveau moyen de stress "
            f"est de {stress_moyen}/10. Ces résultats montrent que les conditions de transport "
            f"peuvent influencer la vie quotidienne des étudiants, notamment en matière de stress, "
            f"de fatigue, de dépenses et de ponctualité."
        )

        st.divider()

        # =========================
        # TÉLÉCHARGEMENT DES DONNÉES
        # =========================
        csv = df_filtre.to_csv(index=False).encode("utf-8")

        st.download_button(
            label="📥 Télécharger les données filtrées en CSV",
            data=csv,
            file_name="donnees_transport_etudiants.csv",
            mime="text/csv"
        )

        # =========================
        # DONNÉES BRUTES
        # =========================
        with st.expander("Voir les données brutes"):
            st.dataframe(df_filtre, hide_index=True, use_container_width=True)