import base64
import os
import pandas as pd
import streamlit as st

try:
    from fpdf import FPDF
    FPDF_AVAILABLE = True
except Exception:
    FPDF_AVAILABLE = False

# 1. Configuration de la page (Mode Wide)
st.set_page_config(
    page_title="Portail Académique - Faculté de Technologie",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)


def get_logo_base64():
    candidates = [
        "images.png",
        "logo_tlemcen.png",
        "images_2.png",
        "logo.png",
        "logo.jpg",
        "logo.jpeg",
    ]
    for fname in candidates:
        if os.path.exists(fname):
            with open(fname, "rb") as f:
                return base64.b64encode(f.read()).decode("utf-8")
    return ""


def get_logo_path():
    candidates = [
        "images.png",
        "logo_tlemcen.png",
        "images_2.png",
        "logo.png",
        "logo.jpg",
        "logo.jpeg",
    ]
    for fname in candidates:
        if os.path.exists(fname):
            return fname
    return ""


logo_b64 = get_logo_base64()
logo_src = f"data:image/png;base64,{logo_b64}" if logo_b64 else ""

# Logo devant "Université Abou Bekr Belkaïd - Tlemcen"
logo_inline_univ = (
    f'<img src="{logo_src}" alt="Logo Université de Tlemcen" class="univ-logo-inline">'
    if logo_src
    else "🏛️"
)

# Logo dans la barre latérale
logo_sidebar_html = (
    f"""
    <div class="logo-iser-box">
        <img src="{logo_src}" alt="Logo Université de Tlemcen" class="logo-iser-img">
        <div class="logo-iser-caption">UABT • Tlemcen</div>
    </div>
    """
    if logo_src
    else ""
)

# 2. Style CSS Professionnel "Dark & Waw UI"
st.markdown(
    """
<style>
    @import url('https://fonts.googleapis.com/css2?family=Caveat:wght@600;700&display=swap');

    .stApp {
        background-color: #121212;
        color: #E0E0E0;
        font-family: 'Segoe UI', -apple-system, BlinkMacSystemFont, Roboto, Helvetica, Arial, sans-serif;
    }

    .header-container {
        background: linear-gradient(135deg, #191E24 0%, #232C37 55%, #1A2421 100%);
        padding: 32px 38px;
        border-radius: 22px;
        color: #FFFFFF;
        text-align: center;
        box-shadow: 0 14px 36px rgba(0, 0, 0, 0.55);
        border: 1px solid rgba(76, 175, 80, 0.28);
        margin-bottom: 28px;
        transition: transform 0.35s cubic-bezier(0.16, 1, 0.3, 1), box-shadow 0.35s ease, border-color 0.35s ease;
    }

    .header-container:hover {
        transform: translateY(-2px) scale(1.01);
        box-shadow: 0 18px 42px rgba(35, 122, 87, 0.28);
        border-color: rgba(76, 175, 80, 0.65);
    }

    .univ-line {
        display: inline-flex;
        align-items: center;
        justify-content: center;
        gap: 12px;
        flex-wrap: wrap;
        margin-bottom: 8px;
    }

    .univ-logo-inline {
        width: 52px;
        height: 52px;
        object-fit: contain;
        background: #FFFFFF;
        padding: 4px;
        border-radius: 12px;
        border: 1.5px solid rgba(76, 175, 80, 0.65);
        box-shadow: 0 4px 14px rgba(0, 0, 0, 0.35);
        vertical-align: middle;
    }

    .univ-title {
        font-family: 'Caveat', cursive, sans-serif;
        font-size: 2.25rem;
        font-weight: 700;
        letter-spacing: 0.8px;
        color: #66BB6A;
        text-shadow: 0 2px 6px rgba(0,0,0,0.35);
        line-height: 1.15;
    }

    .portal-title {
        font-size: 2.15rem;
        font-weight: 900;
        margin: 0;
        color: #FFFFFF;
        text-shadow: 0 2px 6px rgba(0,0,0,0.5);
    }

    .portal-badge {
        display: inline-block;
        margin-top: 10px;
        padding: 5px 14px;
        border-radius: 999px;
        font-size: 0.82rem;
        font-weight: 600;
        color: #C8E6C9;
        background: rgba(76, 175, 80, 0.14);
        border: 1px solid rgba(76, 175, 80, 0.35);
    }

    .logo-iser-box {
        background: linear-gradient(145deg, #1E242B 0%, #26303A 100%);
        border: 1px solid rgba(76, 175, 80, 0.35);
        border-radius: 16px;
        padding: 14px 12px;
        margin-bottom: 16px;
        text-align: center;
        box-shadow: 0 8px 20px rgba(0, 0, 0, 0.35);
    }

    .logo-iser-img {
        width: 78px;
        height: 78px;
        object-fit: contain;
        background: #FFFFFF;
        padding: 6px;
        border-radius: 14px;
        margin: 0 auto 8px auto;
        display: block;
        box-shadow: 0 4px 12px rgba(0,0,0,0.3);
    }

    .logo-iser-caption {
        font-size: 0.82rem;
        font-weight: 700;
        color: #A5D6A7;
        letter-spacing: 0.6px;
    }

    .profil-card {
        background: linear-gradient(135deg, #1A222B 0%, #222B35 100%);
        border: 1px solid #354454;
        border-left: 6px solid #4CAF50;
        border-radius: 16px;
        padding: 22px 26px;
        margin-bottom: 14px;
        box-shadow: 0 8px 22px rgba(0,0,0,0.35);
    }

    .card-waw {
        border-radius: 16px;
        padding: 22px;
        color: white;
        text-align: center;
        box-shadow: 0 8px 20px rgba(0,0,0,0.3);
        transition: transform 0.3s ease, box-shadow 0.3s ease;
        margin-bottom: 20px;
    }
    .card-waw:hover {
        transform: translateY(-5px) scale(1.02);
        box-shadow: 0 12px 25px rgba(0,0,0,0.5);
    }

    .bg-1 { background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); }
    .bg-2 { background: linear-gradient(135deg, #11998e 0%, #38ef7d 100%); }
    .bg-3 { background: linear-gradient(135deg, #FF8008 0%, #FFC837 100%); }
    .bg-4 { background: linear-gradient(135deg, #FC466B 0%, #3F5EFB 100%); }

    .card-titre { font-size: 1.05rem; font-weight: 600; margin-bottom: 10px; opacity: 0.95; letter-spacing: 0.5px; text-transform: uppercase; }
    .card-valeur { font-size: 2.4rem; font-weight: 900; margin: 0; text-shadow: 0 2px 4px rgba(0,0,0,0.2); }

    section[data-testid="stSidebar"] {
        background-color: #181818;
        border-right: 1px solid #2C2C2C;
    }

    .stButton>button, .stDownloadButton>button {
        width: 100%;
        border-radius: 12px;
        font-weight: 600;
        background-color: #2D2D2D;
        color: #FFFFFF;
        border: 1px solid #444444;
        transition: all 0.3s cubic-bezier(0.16, 1, 0.3, 1) !important;
    }
    .stButton>button:hover, .stDownloadButton>button:hover {
        background-color: #237A57 !important;
        border-color: #4CAF50 !important;
        transform: scale(1.02) !important;
        box-shadow: 0 6px 20px rgba(35, 122, 87, 0.4);
    }

    .stTabs [data-baseweb="tab-list"] {
        gap: 10px;
    }
    .stTabs [data-baseweb="tab"] {
        background-color: #1E1E1E;
        color: #CCCCCC;
        border-radius: 8px 8px 0px 0px;
        padding: 10px 20px;
        border: 1px solid #333333;
    }
    .stTabs [aria-selected="true"] {
        background-color: #2D2D2D !important;
        color: #FFFFFF !important;
        border-bottom: 2px solid #237A57 !important;
    }

    /* Footer / Bas de page sobre et apaisé */
    .sbider-footer {
        margin-top: 48px;
        padding: 18px 26px;
        background: #171B20;
        border: 1px solid #28303A;
        border-top: 2px solid rgba(102, 187, 106, 0.55);
        border-radius: 16px;
        display: flex;
        align-items: flex-start;
        justify-content: space-between;
        gap: 24px;
        flex-wrap: wrap;
        box-shadow: 0 8px 20px rgba(0, 0, 0, 0.28);
    }

    .sbider-left {
        display: flex;
        flex-direction: column;
        gap: 4px;
        max-width: 420px;
    }

    .sbider-title {
        font-weight: 600;
        color: #C8D3DE;
        font-size: 0.94rem;
        letter-spacing: 0.2px;
    }

    .sbider-sub {
        color: #8796A5;
        font-size: 0.82rem;
        line-height: 1.45;
    }

    .sbider-right {
        text-align: right;
        color: #9BB0C1;
        font-size: 0.86rem;
        font-weight: 500;
        line-height: 1.5;
    }

    .sbider-heading {
        color: #81C784;
        font-weight: 600;
        margin-bottom: 2px;
    }

    .sbider-list {
        list-style: none;
        margin: 2px 0 10px 0;
        padding: 0;
        color: #D6DEE6;
        font-weight: 400;
    }

    .sbider-list li {
        margin: 2px 0;
    }

    .sbider-encadrement {
        color: #A5D6A7;
        font-weight: 500;
    }

    hr {
        margin: 25px 0;
        border: none;
        border-top: 1px solid #333333;
    }
</style>
""",
    unsafe_allow_html=True,
)

# 3. En-tête Pro avec Logo Université de Tlemcen à la place de l'icône maison
st.markdown(
    f"""
<div class="header-container">
    <div class="univ-line">
        {logo_inline_univ}
        <span class="univ-title">Université Abou Bekr Belkaïd - Tlemcen | Faculté de Technologie</span>
    </div>
    <div class="portal-title">🎓 Portail Académique & Gestion Intégrée des Emplois du Temps</div>
    <div class="portal-badge">✨ Espace Enseignants • Spécialités • Listes Étudiants • Classement</div>
</div>
""",
    unsafe_allow_html=True,
)

AR_TO_FR_NAMES = {
    "مرياح محمد": "MERIAH.M",
    "مرياح": "MERIAH.M",
    "بوعناتي سيدي محمد": "BOUANATI.S",
    "بوعناتي": "BOUANATI.S",
    "بغلي لطفي": "BAGHLI",
    "بغلي": "BAGHLI",
    "بلعيد علي": "BELAID",
    "بلعيد": "BELAID",
    "بلبشير أحمد": "BELBACHIR",
    "بلبشير": "BELBACHIR",
}


def normaliser_recherche_prof(texte):
    t = " ".join(str(texte).strip().split())
    t_lower = t.lower()
    if t_lower in AR_TO_FR_NAMES:
        return AR_TO_FR_NAMES[t_lower].upper()
    for ar_key, fr_val in AR_TO_FR_NAMES.items():
        if ar_key in t_lower:
            return fr_val.upper()
    return t.upper()


def lire_csv_fichier(source, required_col=None):
    for sep in [";", ",", "\t"]:
        for enc in ["cp1252", "utf-8-sig", "latin1", "utf-8"]:
            try:
                if hasattr(source, "seek"):
                    source.seek(0)
                df_temp = pd.read_csv(source, sep=sep, encoding=enc)
                df_temp.columns = df_temp.columns.astype(str).str.strip()
                if required_col is None or required_col in df_temp.columns:
                    return df_temp
            except Exception:
                continue
    return pd.DataFrame()


def load_annuaire(uploaded_annuaire=None):
    raw_df = pd.DataFrame()
    if uploaded_annuaire is not None:
        if uploaded_annuaire.name.lower().endswith(".csv"):
            raw_df = lire_csv_fichier(uploaded_annuaire)
        elif uploaded_annuaire.name.lower().endswith((".xlsx", ".xls")):
            try:
                raw_df = pd.read_excel(uploaded_annuaire)
            except Exception:
                pass
    else:
        ann_name = "Annuaire_Complet_GEE_Toutes_Specialites.csv"
        if os.path.exists(ann_name):
            raw_df = lire_csv_fichier(ann_name)

    if raw_df.empty:
        return pd.DataFrame()

    header_idx = None
    for idx, row in raw_df.iterrows():
        row_vals = [str(v).strip() for v in row.values if pd.notna(v)]
        if "Nom" in row_vals and "Prénom" in row_vals:
            header_idx = idx
            break

    if header_idx is not None:
        cols = [
            str(v).strip() if pd.notna(v) else f"Col_{i}"
            for i, v in enumerate(raw_df.loc[header_idx].values)
        ]
        df_ann = raw_df.loc[header_idx + 1 :].copy()
        df_ann.columns = cols
    else:
        df_ann = raw_df.copy()

    df_ann = df_ann.dropna(how="all")
    if "Nom" in df_ann.columns:
        df_ann["Nom"] = df_ann["Nom"].astype(str).str.strip()
        df_ann = df_ann[df_ann["Nom"].str.upper().isin(["", "NAN", "NONE"]) == False]
        df_ann["Nom_clean"] = (
            df_ann["Nom"].str.upper().str.replace(r"\s+", " ", regex=True).str.strip()
        )
    return df_ann.reset_index(drop=True)


def load_data(uploaded_ppa=None, uploaded_excel=None):
    df_ppa = pd.DataFrame()

    if uploaded_ppa is not None:
        nom_fichier = uploaded_ppa.name.lower()
        if nom_fichier.endswith(".csv"):
            df_ppa = lire_csv_fichier(uploaded_ppa, required_col="Professeur")
        elif nom_fichier.endswith((".xlsx", ".xls")):
            try:
                xls_ppa = pd.ExcelFile(uploaded_ppa)
                for sheet in xls_ppa.sheet_names:
                    temp_s = pd.read_excel(xls_ppa, sheet_name=sheet)
                    temp_s.columns = temp_s.columns.astype(str).str.strip()
                    if "Professeur" in temp_s.columns:
                        df_ppa = temp_s
                        break
            except Exception:
                pass

    if df_ppa.empty:
        ppa_files = [
            f for f in os.listdir(".") if "PPA" in f and f.lower().endswith(".csv")
        ]
        if ppa_files:
            df_ppa = lire_csv_fichier(ppa_files[0], required_col="Professeur")
        else:
            df_ppa = pd.DataFrame(
                {
                    "Professeur": ["MERIAH.M"],
                    "Jour": ["LUNDI"],
                    "Horaire": ["08:30 à 10:00"],
                    "Durée": ["1.5 Heure(s)"],
                    "Type de séance": ["COURS"],
                    "Salle / Laboratoire": ["Amphi A"],
                    "Spécialité": ["Electronique-4 ING-G11-S1"],
                }
            )

    sheets_dict = {}
    if uploaded_excel is not None:
        try:
            xls = pd.ExcelFile(uploaded_excel)
            for sheet in xls.sheet_names:
                sheets_dict[sheet] = pd.read_excel(xls, sheet_name=sheet)
        except Exception:
            pass
    else:
        excel_filename = "Listes_Etudiants_Fichiers_Separés_FR_Custom.xlsx"
        if os.path.exists(excel_filename):
            try:
                xls = pd.ExcelFile(excel_filename)
                for sheet in xls.sheet_names:
                    df_sheet = pd.read_excel(xls, sheet_name=sheet)
                    sheets_dict[sheet] = df_sheet
            except Exception:
                pass

    return df_ppa, sheets_dict


def _clean_pdf_text(text, max_token_len=36):
    cleaned = str(text).encode("latin-1", errors="replace").decode("latin-1")
    parts = []
    for token in cleaned.split(" "):
        if len(token) > max_token_len:
            chunks = [
                token[i : i + max_token_len] for i in range(0, len(token), max_token_len)
            ]
            parts.append(" ".join(chunks))
        else:
            parts.append(token)
    return " ".join(parts)


def _estimate_lines(pdf_obj, text, col_w):
    txt = _clean_pdf_text(text)
    if not txt:
        return 1
    total_lines = 0
    for paragraph in txt.split("\n"):
        words = paragraph.split(" ")
        cur = ""
        lines_p = 1
        for w in words:
            test = f"{cur} {w}".strip()
            if pdf_obj.get_string_width(test) <= (col_w - 2):
                cur = test
            else:
                lines_p += 1
                cur = w
        total_lines += max(lines_p, 1)
    return max(total_lines, 1)


def _draw_section_banner(pdf, title_text):
    pdf.set_x(12)
    y = pdf.get_y()
    pdf.set_fill_color(235, 246, 240)
    pdf.set_draw_color(46, 125, 86)
    pdf.rect(12, y, 186, 7.5, style="F")
    pdf.rect(12, y, 1.5, 7.5, style="F")
    pdf.set_xy(16, y + 1.2)
    pdf.set_font("Helvetica", "B", 10.5)
    pdf.set_text_color(24, 78, 52)
    pdf.cell(180, 5, _clean_pdf_text(title_text), ln=1)
    pdf.ln(2.5)


def generer_fiche_resume_texte(
    nom_affiche,
    nom_complet,
    grade_val,
    spec_val,
    email_val,
    travaux_val,
    heures_total,
    jours_travail,
    seances_cours,
    seances_td,
    seances_tp,
    prof_df,
):
    lignes = [
        "=================================================================",
        "FICHE RÉSUMÉ ENSEIGNANT - UNIVERSITÉ ABOU BEKR BELKAÏD (TLEMCEN)",
        "Faculté de Technologie • Portail Académique",
        "=================================================================",
        f"Enseignant (Emploi) : {nom_affiche}",
    ]
    if nom_complet:
        lignes.append(f"Nom & Prénom (Annuaire) : {nom_complet}")
    if grade_val and grade_val.lower() != "nan":
        lignes.append(f"Grade / Cadre : {grade_val}")
    if spec_val and spec_val.lower() != "nan":
        lignes.append(f"Spécialité : {spec_val}")
    if email_val and email_val.lower() != "nan":
        lignes.append(f"E-mail : {email_val}")
    if travaux_val and travaux_val.lower() != "nan":
        lignes.append(f"Domaines de Recherche & Travaux : {travaux_val}")

    lignes.extend(
        [
            "-----------------------------------------------------------------",
            "RÉSUMÉ DE LA CHARGE HORAIRE",
            "-----------------------------------------------------------------",
            f"Volume Horaire Total : {heures_total:g} H",
            f"Jours Actifs : {jours_travail} J",
            f"Séances COURS : {seances_cours} | TD : {seances_td} | TP : {seances_tp}",
            "-----------------------------------------------------------------",
            "DÉTAIL DES SÉANCES",
            "-----------------------------------------------------------------",
        ]
    )

    if not prof_df.empty:
        for _, r in prof_df.iterrows():
            jour = str(r.get("Jour", ""))
            horaire = str(r.get("Horaire", ""))
            duree = str(r.get("Durée", ""))
            type_s = str(r.get("Type de séance", ""))
            salle = str(r.get("Salle / Laboratoire", ""))
            specialite = str(r.get("Spécialité", ""))
            lignes.append(
                f"- {jour} | {horaire} ({duree}) | {type_s} | {salle} | {specialite}"
            )
    else:
        lignes.append("Aucune séance enregistrée dans l'emploi du temps.")

    lignes.append("=================================================================")
    return "\n".join(lignes)


def generer_fiche_resume_pdf(
    nom_affiche,
    nom_complet,
    grade_val,
    spec_val,
    email_val,
    travaux_val,
    heures_total,
    jours_travail,
    seances_cours,
    seances_td,
    seances_tp,
    prof_df,
):
    if not FPDF_AVAILABLE:
        return None

    try:
        pdf = FPDF(orientation="P", unit="mm", format="A4")
        pdf.set_margins(left=12, top=12, right=12)
        pdf.c_margin = 1
        pdf.set_auto_page_break(auto=True, margin=14)
        pdf.add_page()

        usable_w = 186
        text_x = 12
        logo_path = get_logo_path()
        if logo_path:
            try:
                pdf.image(logo_path, x=12, y=10, w=16)
                text_x = 31
                usable_w = 167
            except Exception:
                text_x = 12
                usable_w = 186

        pdf.set_xy(text_x, 11)
        pdf.set_font("Helvetica", "B", 12)
        pdf.set_text_color(25, 85, 55)
        pdf.multi_cell(
            usable_w,
            6,
            _clean_pdf_text("Universite Abou Bekr Belkaid - Tlemcen"),
        )

        pdf.set_x(text_x)
        pdf.set_font("Helvetica", "", 9.5)
        pdf.set_text_color(70, 80, 90)
        pdf.multi_cell(
            usable_w,
            5,
            _clean_pdf_text("Faculte de Technologie - Fiche Resume Enseignant"),
        )

        pdf.set_xy(12, max(pdf.get_y() + 4, 29))
        pdf.set_draw_color(40, 140, 90)
        pdf.set_line_width(0.6)
        pdf.line(12, pdf.get_y(), 198, pdf.get_y())
        pdf.ln(5)

        # 1. Informations Enseignant (tableau aligné Label / Valeur)
        _draw_section_banner(pdf, "1. Informations Enseignant")

        info_rows = [("Code / Emploi", nom_affiche)]
        if nom_complet:
            info_rows.append(("Nom & Prenom", nom_complet))
        if grade_val and grade_val.lower() != "nan":
            info_rows.append(("Grade / Cadre", grade_val))
        if spec_val and spec_val.lower() != "nan":
            info_rows.append(("Specialite", spec_val))
        if email_val and email_val.lower() != "nan":
            info_rows.append(("E-mail", email_val))
        if travaux_val and travaux_val.lower() != "nan":
            info_rows.append(("Recherche & Travaux", travaux_val))

        label_w = 42
        val_w = 144
        line_h_info = 5.0
        pdf.set_draw_color(205, 215, 222)

        for idx, (lbl, val) in enumerate(info_rows):
            n_lines = _estimate_lines(pdf, val, val_w)
            box_h = max(n_lines * line_h_info + 2.4, 7.0)

            if pdf.get_y() + box_h > (297 - 14):
                pdf.add_page()
                _draw_section_banner(pdf, "1. Informations Enseignant (suite)")

            y_cur = pdf.get_y()
            pdf.set_fill_color(242, 246, 249)
            pdf.rect(12, y_cur, label_w, box_h, style="DF")

            if idx % 2 == 0:
                pdf.set_fill_color(255, 255, 255)
            else:
                pdf.set_fill_color(249, 251, 253)
            pdf.rect(12 + label_w, y_cur, val_w, box_h, style="DF")

            pdf.set_xy(14, y_cur + 1.2)
            pdf.set_font("Helvetica", "B", 8.8)
            pdf.set_text_color(35, 52, 68)
            pdf.cell(label_w - 4, 4.8, _clean_pdf_text(lbl))

            pdf.set_xy(12 + label_w + 2, y_cur + 1.2)
            pdf.set_font("Helvetica", "", 8.8)
            pdf.set_text_color(25, 25, 25)
            pdf.multi_cell(val_w - 4, line_h_info, _clean_pdf_text(val), border=0)

            pdf.set_xy(12, y_cur + box_h)

        pdf.ln(5)

        # 2. Resume de la Charge Horaire (grille alignée de 5 blocs)
        _draw_section_banner(pdf, "2. Resume de la Charge Horaire")

        kpi_items = [
            ("Volume Horaire", f"{heures_total:g} H", (28, 94, 62)),
            ("Jours Actifs", f"{jours_travail} J", (36, 92, 138)),
            ("Cours", str(seances_cours), (45, 118, 82)),
            ("TD", str(seances_td), (68, 94, 128)),
            ("TP", str(seances_tp), (158, 104, 28)),
        ]
        kpi_w = 186 / 5
        kpi_h = 14.5
        y_kpi = pdf.get_y()

        for i, (k_title, k_val, rgb) in enumerate(kpi_items):
            x_k = 12 + i * kpi_w
            pdf.set_fill_color(248, 250, 252)
            pdf.set_draw_color(205, 215, 222)
            pdf.rect(x_k, y_kpi, kpi_w, kpi_h, style="DF")

            pdf.set_fill_color(*rgb)
            pdf.rect(x_k, y_kpi, kpi_w, 1.3, style="F")

            pdf.set_xy(x_k + 1, y_kpi + 2.4)
            pdf.set_font("Helvetica", "B", 7.8)
            pdf.set_text_color(95, 108, 120)
            pdf.cell(kpi_w - 2, 4.0, _clean_pdf_text(k_title), align="C")

            pdf.set_xy(x_k + 1, y_kpi + 7.0)
            pdf.set_font("Helvetica", "B", 10.5)
            pdf.set_text_color(*rgb)
            pdf.cell(kpi_w - 2, 5.5, _clean_pdf_text(k_val), align="C")

        pdf.set_xy(12, y_kpi + kpi_h + 5)

        # 3. Detail des Seances (tableau structuré)
        _draw_section_banner(pdf, "3. Detail des Seances")

        if not prof_df.empty:
            col_widths = [24, 30, 24, 20, 32, 56]
            headers = ["Jour", "Horaire", "Duree", "Type", "Salle", "Specialite"]

            def draw_table_header():
                pdf.set_x(12)
                pdf.set_font("Helvetica", "B", 8.5)
                pdf.set_fill_color(28, 94, 62)
                pdf.set_text_color(255, 255, 255)
                pdf.set_draw_color(28, 94, 62)
                for h_text, w_col in zip(headers, col_widths):
                    pdf.cell(
                        w_col,
                        7.5,
                        _clean_pdf_text(h_text),
                        border=1,
                        align="C",
                        fill=True,
                    )
                pdf.ln(7.5)

            draw_table_header()

            pdf.set_font("Helvetica", "", 8.2)
            pdf.set_draw_color(195, 205, 215)
            pdf.set_text_color(25, 25, 25)

            for idx, (_, r) in enumerate(prof_df.iterrows()):
                row_vals = [
                    str(r.get("Jour", "")),
                    str(r.get("Horaire", "")),
                    str(r.get("Durée", "")),
                    str(r.get("Type de séance", "")),
                    str(r.get("Salle / Laboratoire", "")),
                    str(r.get("Spécialité", "")),
                ]
                max_lines = max(
                    _estimate_lines(pdf, val, w_col)
                    for val, w_col in zip(row_vals, col_widths)
                )
                line_h = 4.6
                row_h = max(max_lines * line_h + 2.0, 6.8)

                if pdf.get_y() + row_h > (297 - 14):
                    pdf.add_page()
                    draw_table_header()
                    pdf.set_font("Helvetica", "", 8.2)
                    pdf.set_draw_color(195, 205, 215)
                    pdf.set_text_color(25, 25, 25)

                if idx % 2 == 0:
                    pdf.set_fill_color(246, 250, 248)
                else:
                    pdf.set_fill_color(255, 255, 255)

                y_start = pdf.get_y()
                x_cur = 12
                for val, w_col in zip(row_vals, col_widths):
                    pdf.rect(x_cur, y_start, w_col, row_h, style="DF")
                    pdf.set_xy(x_cur + 1, y_start + 1.0)
                    pdf.multi_cell(
                        w_col - 2,
                        line_h,
                        _clean_pdf_text(val),
                        border=0,
                        align="L",
                    )
                    x_cur += w_col

                pdf.set_xy(12, y_start + row_h)
        else:
            pdf.set_x(12)
            pdf.set_font("Helvetica", "", 9.5)
            pdf.multi_cell(
                186,
                5.5,
                _clean_pdf_text("Aucune seance enregistree dans l'emploi du temps."),
            )

        out = pdf.output(dest="S")
        if isinstance(out, (bytes, bytearray)):
            return bytes(out)
        return out.encode("latin-1")
    except Exception:
        return None


try:
    if "selected_domain" not in st.session_state:
        st.session_state.selected_domain = None

    with st.sidebar:
        if logo_sidebar_html:
            st.markdown(logo_sidebar_html, unsafe_allow_html=True)
        else:
            st.image("https://cdn-icons-png.flaticon.com/512/3135/3135810.png", width=80)

        st.header("🔍 Recherche Enseignant")
        nom_prof = st.text_input("Nom du professeur :", placeholder="Ex:MERIAH.M")

        st.markdown("---")
        st.subheader("📤 Charger un nouveau fichier")
        uploaded_ppa = st.file_uploader(
            "Nouveau fichier emplois (CSV / Excel)",
            type=["csv", "xlsx", "xls"],
            key="upload_ppa",
        )
        uploaded_excel = st.file_uploader(
            "Nouveau fichier listes étudiants (Excel)",
            type=["xlsx", "xls"],
            key="upload_excel",
        )
        uploaded_ann = st.file_uploader(
            "Annuaire enseignants (CSV / Excel)",
            type=["csv", "xlsx", "xls"],
            key="upload_ann",
        )

        st.markdown("---")
        st.subheader("📂 Domaines & Spécialités")
        st.caption("Accès direct aux espaces spécialisés :")

        if st.button("⚡ Électronique"):
            st.session_state.selected_domain = "Électronique"
        if st.button("🔌 Électrotechnique"):
            st.session_state.selected_domain = "Électrotechnique"
        if st.button("⚙️ Automatique"):
            st.session_state.selected_domain = "Automatique"
        if st.button("📈 Instrumentation & CE"):
            st.session_state.selected_domain = "Instrumentation"

        if st.session_state.selected_domain is not None:
            if st.button("🏠 Accueil Principal"):
                st.session_state.selected_domain = None

        st.markdown("---")
        st.caption("✨ Plateforme Universitaire Officielle")

    df, sheets_dict = load_data(uploaded_ppa, uploaded_excel)
    df_annuaire = load_annuaire(uploaded_ann)

    if not df.empty:
        df.columns = df.columns.str.strip()
        df["Professeur_clean"] = df["Professeur"].astype(str).str.strip().str.upper()

    def get_matched_sheet(choix_spec):
        choix_upper = str(choix_spec).upper()
        if "ELECTRONIQUE-4" in choix_upper or "I4" in choix_upper:
            return "Liste I4 ELN"
        elif "ELECTRONIQUE-3" in choix_upper or (
            "I3" in choix_upper and "ELN" in choix_upper
        ):
            return "Liste I3 ELN"
        elif "ELECTROTECHNIQUE-3" in choix_upper or (
            "I3" in choix_upper and "ELT" in choix_upper
        ):
            return "Liste I3 ELT"
        elif "ELECTRONIQUE-5" in choix_upper or "I5" in choix_upper:
            return "Liste I5 ELN"
        elif "ELECTRONIQUE-1" in choix_upper or "I1" in choix_upper:
            return "Liste I1 ELT"
        elif "ELECTRONIQUE-2" in choix_upper or "I2" in choix_upper:
            return "Liste I2 ELT"
        elif "ELECTROTECHNIQUE-1" in choix_upper:
            return "Liste I1 ELT"
        elif "ELECTROTECHNIQUE-2" in choix_upper:
            return "Liste I2 ELT"
        elif "ELECTRONIQUE-L2" in choix_upper:
            return "Liste L2 ELN"
        elif "ELECTROTECHNIQUE-L2" in choix_upper:
            return "Liste L2 ELT"
        elif "AUTOMATIQUE-L2" in choix_upper:
            return "Liste L2 AUTO"
        elif "ELECTRONIQUE-L3" in choix_upper:
            return "Liste L3 ELN"
        elif "ELECTROTECHNIQUE-L3" in choix_upper:
            return "Liste L3 ELT"
        elif "AUTOMATIQUE-L3" in choix_upper:
            return "Liste L3 AUTO"
        elif "M1" in choix_upper and "AII" in choix_upper:
            return "Liste M1 AII"
        elif "M1" in choix_upper and "CE" in choix_upper:
            return "Liste M1 CE"
        elif "M1" in choix_upper and "INST" in choix_upper:
            return "Liste M1 INST"
        elif "M2" in choix_upper and "AII" in choix_upper:
            return "Liste M2 AII"
        elif "M2" in choix_upper and "CE" in choix_upper:
            return "Liste M2 CE"
        elif "M2" in choix_upper and "INST" in choix_upper:
            return "Liste M2 INST"
        return list(sheets_dict.keys())[0] if sheets_dict else None

    if st.session_state.selected_domain is not None:
        domaine_choisi = st.session_state.selected_domain
        st.markdown(f"## 🚀 Espace Spécialisé : {domaine_choisi}")
        st.markdown(
            f"Aperçu officiel des filières, sections et effectifs pour le domaine : **{domaine_choisi}**"
        )
        st.write("")

        if sheets_dict:
            domain_data = []
            for sheet_name, df_s in sheets_dict.items():
                spec_name = sheet_name
                if "Spécialité" in df_s.columns:
                    vals = df_s["Spécialité"].dropna().unique()
                    if len(vals) > 0:
                        spec_name = str(vals[0])

                if (
                    domaine_choisi.upper() in spec_name.upper()
                    or (domaine_choisi == "Électronique" and "ELN" in sheet_name.upper())
                    or (
                        domaine_choisi == "Électrotechnique"
                        and "ELT" in sheet_name.upper()
                    )
                    or (domaine_choisi == "Automatique" and "AUTO" in sheet_name.upper())
                    or (
                        domaine_choisi == "Instrumentation"
                        and ("INST" in sheet_name.upper() or "CE" in sheet_name.upper())
                    )
                ):
                    domain_data.append(
                        {
                            "Spécialité": spec_name,
                            "Section": sheet_name,
                            "Total Étudiants": len(df_s),
                        }
                    )

            if domain_data:
                df_dom = pd.DataFrame(domain_data)
                h_table = min(max(len(df_dom) * 40 + 40, 100), 300)
                st.dataframe(
                    df_dom[["Spécialité", "Section", "Total Étudiants"]],
                    use_container_width=True,
                    height=h_table,
                    hide_index=True,
                )
            else:
                st.info(f"Aucune donnée enregistrée pour {domaine_choisi}.")
        else:
            st.error("Fichier Excel introuvable.")

        if st.button("⬅️ Retour au Portail Principal"):
            st.session_state.selected_domain = None

    else:
        main_tab1, main_tab2 = st.tabs(
            ["👤 Espace Enseignant & Étudiants", "🏆 Classement Général"]
        )

        with main_tab1:
            if nom_prof and nom_prof.strip():
                nom_recherche = normaliser_recherche_prof(nom_prof)
                base_nom = nom_recherche.split(".")[0].strip()

                prof_df = pd.DataFrame()
                if not df.empty and "Professeur_clean" in df.columns:
                    prof_df = df[df["Professeur_clean"] == nom_recherche]
                    if prof_df.empty and base_nom:
                        prof_df = df[
                            df["Professeur_clean"].str.startswith(base_nom, na=False)
                        ]

                ann_match = pd.DataFrame()
                if (
                    not df_annuaire.empty
                    and "Nom_clean" in df_annuaire.columns
                    and base_nom
                ):
                    ann_match = df_annuaire[df_annuaire["Nom_clean"] == base_nom]
                    if ann_match.empty:
                        ann_match = df_annuaire[
                            df_annuaire["Nom_clean"].str.contains(
                                base_nom, regex=False, na=False
                            )
                        ]

                if not prof_df.empty or not ann_match.empty:
                    nom_complet = ""
                    grade_val = ""
                    spec_val = ""
                    email_val = ""
                    travaux_val = ""

                    if not ann_match.empty:
                        r_ann = ann_match.iloc[0]
                        nom_complet = (
                            f"{r_ann.get('Nom', '')} {r_ann.get('Prénom', '')}".strip()
                        )
                        grade_val = str(r_ann.get("Grade", "")).strip()
                        spec_val = str(r_ann.get("Spécialité", "")).strip()
                        email_val = str(r_ann.get("E-mail", "")).strip()
                        travaux_val = str(
                            r_ann.get("Domaines de Recherche & Principaux Travaux", "")
                        ).strip()

                        email_html = (
                            f"<p style='margin:4px 0;'><b>✉️ E-mail :</b> {email_val}</p>"
                            if email_val and email_val.lower() != "nan"
                            else ""
                        )
                        travaux_html = (
                            f"<p style='margin:6px 0 0 0;'><b>🔬 Ce qu'il fait / Recherche & Travaux :</b> {travaux_val}</p>"
                            if travaux_val and travaux_val.lower() != "nan"
                            else ""
                        )

                        st.markdown(
                            f"""
                        <div class="profil-card">
                            <h3 style="margin:0 0 8px 0; color:#4CAF50;">👨‍🏫 {nom_complet}</h3>
                            <p style="margin:4px 0;"><b>🎖️ Grade / Cadre :</b> {grade_val} &nbsp;|&nbsp; <b>🎓 Domaine / Spécialité :</b> {spec_val}</p>
                            {email_html}
                            {travaux_html}
                        </div>
                        """,
                            unsafe_allow_html=True,
                        )
                    else:
                        st.success(
                            f"🎉 Emploi du temps chargé avec succès pour le Professeur : **{prof_df.iloc[0]['Professeur']}**"
                        )

                    jours_travail = (
                        prof_df["Jour"].nunique()
                        if not prof_df.empty and "Jour" in prof_df.columns
                        else 0
                    )
                    heures_total = (
                        pd.to_numeric(
                            prof_df["Durée"]
                            .astype(str)
                            .str.extract(r"([\d.]+)")
                            .iloc[:, 0],
                            errors="coerce",
                        )
                        .fillna(0)
                        .sum()
                        if not prof_df.empty and "Durée" in prof_df.columns
                        else 0
                    )
                    seances_cours = (
                        len(
                            prof_df[
                                prof_df["Type de séance"].astype(str).str.upper()
                                == "COURS"
                            ]
                        )
                        if not prof_df.empty and "Type de séance" in prof_df.columns
                        else 0
                    )
                    seances_td = (
                        len(
                            prof_df[
                                prof_df["Type de séance"].astype(str).str.upper()
                                == "TD"
                            ]
                        )
                        if not prof_df.empty and "Type de séance" in prof_df.columns
                        else 0
                    )
                    seances_tp = (
                        len(
                            prof_df[
                                prof_df["Type de séance"].astype(str).str.upper()
                                == "TP"
                            ]
                        )
                        if not prof_df.empty and "Type de séance" in prof_df.columns
                        else 0
                    )

                    nom_affiche = (
                        prof_df.iloc[0]["Professeur"]
                        if not prof_df.empty
                        else (nom_complet or nom_prof.strip())
                    )
                    base_filename = "".join(
                        c if c.isalnum() or c in ("_", "-") else "_"
                        for c in str(nom_affiche)
                    )

                    fiche_texte = generer_fiche_resume_texte(
                        nom_affiche=nom_affiche,
                        nom_complet=nom_complet,
                        grade_val=grade_val,
                        spec_val=spec_val,
                        email_val=email_val,
                        travaux_val=travaux_val,
                        heures_total=heures_total,
                        jours_travail=jours_travail,
                        seances_cours=seances_cours,
                        seances_td=seances_td,
                        seances_tp=seances_tp,
                        prof_df=prof_df,
                    )

                    dl_col1, dl_col2 = st.columns(2)
                    with dl_col1:
                        st.download_button(
                            label="📥 Télécharger Fiche Résumé (TXT)",
                            data=fiche_texte.encode("utf-8"),
                            file_name=f"{base_filename}_fiche_resume.txt",
                            mime="text/plain",
                        )
                    with dl_col2:
                        pdf_bytes = generer_fiche_resume_pdf(
                            nom_affiche=nom_affiche,
                            nom_complet=nom_complet,
                            grade_val=grade_val,
                            spec_val=spec_val,
                            email_val=email_val,
                            travaux_val=travaux_val,
                            heures_total=heures_total,
                            jours_travail=jours_travail,
                            seances_cours=seances_cours,
                            seances_td=seances_td,
                            seances_tp=seances_tp,
                            prof_df=prof_df,
                        )
                        if pdf_bytes is not None:
                            st.download_button(
                                label="📄 Télécharger Fiche Résumé (PDF)",
                                data=pdf_bytes,
                                file_name=f"{base_filename}_fiche_resume.pdf",
                                mime="application/pdf",
                            )
                        else:
                            st.caption(
                                "ℹ️ Export PDF indisponible (`pip install fpdf` requis)."
                            )

                    if not prof_df.empty:
                        col1, col2, col3, col4 = st.columns(4)

                        with col1:
                            st.markdown(
                                f"""
                            <div class="card-waw bg-1">
                                <div class="card-titre">⏱️ Volume Horaire</div>
                                <div class="card-valeur">{heures_total:g} <span style="font-size:1.2rem">H</span></div>
                            </div>
                            """,
                                unsafe_allow_html=True,
                            )

                        with col2:
                            st.markdown(
                                f"""
                            <div class="card-waw bg-2">
                                <div class="card-titre">📅 Jours Actifs</div>
                                <div class="card-valeur">{jours_travail} <span style="font-size:1.2rem">J</span></div>
                            </div>
                            """,
                                unsafe_allow_html=True,
                            )

                        with col3:
                            st.markdown(
                                f"""
                            <div class="card-waw bg-3">
                                <div class="card-titre">📚 Cours / TD</div>
                                <div class="card-valeur">{seances_cours} / {seances_td}</div>
                            </div>
                            """,
                                unsafe_allow_html=True,
                            )

                        with col4:
                            st.markdown(
                                f"""
                            <div class="card-waw bg-4">
                                <div class="card-titre">🔬 Séances TP</div>
                                <div class="card-valeur">{seances_tp}</div>
                            </div>
                            """,
                                unsafe_allow_html=True,
                            )

                        st.write("---")

                        tab1, tab2 = st.tabs(
                            [
                                "🗓️ Emploi du temps détaillé",
                                "👥 Listes Officielles des Étudiants",
                            ]
                        )

                        with tab1:
                            st.subheader("Détails des séances programmées")
                            colonnes_a_afficher = [
                                c
                                for c in [
                                    "Jour",
                                    "Horaire",
                                    "Durée",
                                    "Type de séance",
                                    "Salle / Laboratoire",
                                    "Spécialité",
                                ]
                                if c in prof_df.columns
                            ]
                            tableau_final = prof_df[colonnes_a_afficher].reset_index(
                                drop=True
                            )

                            def style_tableau(row):
                                type_s = str(row.get("Type de séance", "")).upper()
                                if "COURS" in type_s:
                                    return [
                                        "background-color: #1A332A; color: #81C784; font-weight: 600"
                                    ] * len(row)
                                elif "TD" in type_s:
                                    return [
                                        "background-color: #1A2639; color: #64B5F6; font-weight: 600"
                                    ] * len(row)
                                elif "TP" in type_s:
                                    return [
                                        "background-color: #332B1A; color: #FFB74D; font-weight: 600"
                                    ] * len(row)
                                return [""] * len(row)

                            try:
                                styled_table = tableau_final.style.apply(
                                    style_tableau, axis=1
                                )
                            except Exception:
                                styled_table = tableau_final

                            h_t1 = min(max(len(tableau_final) * 40 + 40, 100), 300)
                            st.dataframe(
                                styled_table,
                                use_container_width=True,
                                height=h_t1,
                                hide_index=True,
                            )

                        with tab2:
                            st.subheader(
                                "📋 Liste officielle des étudiants par spécialité enseignée"
                            )

                            if sheets_dict and "Spécialité" in prof_df.columns:
                                specialites_prof = (
                                    prof_df["Spécialité"].dropna().unique().tolist()
                                )

                                if specialites_prof:
                                    choix_spec = st.selectbox(
                                        "🎯 Sélectionnez la spécialité de l'enseignement :",
                                        specialites_prof,
                                    )
                                    matched_sheet = get_matched_sheet(choix_spec)

                                    if matched_sheet and matched_sheet in sheets_dict:
                                        df_etudiants_spec = sheets_dict[
                                            matched_sheet
                                        ].copy()

                                        st.write("---")
                                        col_g1, col_g2 = st.columns(2)
                                        with col_g1:
                                            st.info(
                                                f"📁 **Onglet Excel associé :** `{matched_sheet}`"
                                            )
                                        with col_g2:
                                            dispo_groupes = ["Tous (G11 & G12)"]
                                            if "Groupe" in df_etudiants_spec.columns:
                                                val_g = (
                                                    df_etudiants_spec["Groupe"]
                                                    .dropna()
                                                    .astype(str)
                                                    .str.strip()
                                                    .unique()
                                                    .tolist()
                                                )
                                                dispo_groupes.extend(val_g)

                                            choix_groupe_ui = st.selectbox(
                                                "👥 Filtrer par Groupe :", dispo_groupes
                                            )

                                        if (
                                            choix_groupe_ui != "Tous (G11 & G12)"
                                            and "Groupe" in df_etudiants_spec.columns
                                        ):
                                            df_etudiants_spec = df_etudiants_spec[
                                                df_etudiants_spec["Groupe"]
                                                .astype(str)
                                                .str.strip()
                                                .str.upper()
                                                == choix_groupe_ui.upper()
                                            ]

                                        st.success(
                                            f"📊 **Total des étudiants affichés :** **{len(df_etudiants_spec)} étudiants**"
                                        )

                                        cols_show = [
                                            c
                                            for c in [
                                                "Groupe",
                                                "N°",
                                                "Nom",
                                                "Prénom",
                                                "Spécialité",
                                            ]
                                            if c in df_etudiants_spec.columns
                                        ]
                                        h_t2 = min(
                                            max(len(df_etudiants_spec) * 35 + 40, 150),
                                            400,
                                        )
                                        st.dataframe(
                                            df_etudiants_spec[cols_show].reset_index(
                                                drop=True
                                            ),
                                            use_container_width=True,
                                            height=h_t2,
                                            hide_index=True,
                                        )
                                    else:
                                        st.warning(
                                            "⚠️ Aucune spécialité trouvée pour cet enseignant."
                                        )
                                else:
                                    st.warning(
                                        "⚠️ Aucune spécialité trouvée pour cet enseignant."
                                    )
                            else:
                                st.error("❌ Fichier Excel introuvable ou vide.")
                else:
                    st.error(
                        "⚠️ Professeur introuvable. Vérifiez l'orthographe exacte dans la barre latérale."
                    )
            else:
                st.info(
                    "👈 **Bienvenue sur le Portail Académique.** Veuillez entrer le nom d'un professeur dans la barre latérale (à gauche) ou explorer les domaines de spécialité pour commencer."
                )

        with main_tab2:
            st.subheader("🏆 Classement Général des Enseignants")
            st.caption(
                "Aperçu analytique de l'activité globale du corps enseignant."
            )

            if (
                not df.empty
                and "Professeur" in df.columns
                and "Durée" in df.columns
            ):
                df_calc = df.copy()
                df_calc["Heures_Num"] = (
                    pd.to_numeric(
                        df_calc["Durée"].astype(str).str.extract(r"([\d.]+)").iloc[:, 0],
                        errors="coerce",
                    )
                    .fillna(0)
                )
                classement_df = (
                    df_calc.groupby("Professeur")
                    .agg(Volume=("Heures_Num", "sum"), Seances=("Professeur", "count"))
                    .reset_index()
                    .sort_values(by="Volume", ascending=False)
                    .reset_index(drop=True)
                )
                classement_df.index += 1
                classement_df.rename(
                    columns={
                        "Professeur": "Enseignant",
                        "Volume": "Volume Horaire Total (H)",
                        "Seances": "Nombre de Séances",
                    },
                    inplace=True,
                )

                h_class = min(max(len(classement_df) * 35 + 40, 150), 420)
                st.dataframe(
                    classement_df[
                        ["Enseignant", "Volume Horaire Total (H)", "Nombre de Séances"]
                    ],
                    use_container_width=True,
                    height=h_class,
                    hide_index=False,
                )
            else:
                st.info("Données de classement indisponibles.")

    # Bas de page sobre et apaisé
    st.markdown(
        """
    <div class="sbider-footer">
        <div class="sbider-left">
            <div class="sbider-title">Portail Académique • Gestion des Emplois du Temps</div>
            <div class="sbider-sub">Application développée dans le cadre du parcours académique en génie électrique et électronique.</div>
        </div>
        <div class="sbider-right">
            <div class="sbider-heading">Réalisé par :</div>
            <ul class="sbider-list">
                <li>HEBBAR Samiya</li>
                <li>ZABOUB Safia</li>
                <li>MAMMAD Meryem</li>
                <li>HADEF Fatima</li>
            </ul>
            <div class="sbider-encadrement">Encadré par : MERIAH Sidi Mohammed</div>
        </div>
    </div>
    """,
        unsafe_allow_html=True,
    )

except Exception as e:
    st.error(f"❌ Une erreur s'est produite lors de l'exécution : {e}")