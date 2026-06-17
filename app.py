import streamlit as st
import pandas as pd
from agent import DataAssistant
import utilis
import matplotlib
import matplotlib.pyplot as plt

# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# PAGE CONFIG
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
st.set_page_config(
    page_title="Placement Dashboard",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# MATPLOTLIB — Clean chart defaults
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
matplotlib.rcParams.update({
    'figure.facecolor': 'white',
    'axes.facecolor': 'white',
    'axes.edgecolor': '#E0E0E0',
    'axes.grid': True,
    'grid.alpha': 0.2,
    'grid.color': '#E0E0E0',
    'font.family': 'sans-serif',
    'font.size': 11,
    'axes.titlesize': 13,
    'axes.titleweight': 'bold',
    'axes.labelsize': 11,
    'axes.spines.top': False,
    'axes.spines.right': False,
})

# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# SESSION STATE
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
if 'dark_mode' not in st.session_state:
    st.session_state.dark_mode = False

# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# 🎨 CSS — Matching the screenshot design
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

# Theme-aware color variables
if st.session_state.dark_mode:
    theme_vars = """
        --bg-page: #0F0F1A;
        --bg-card: #1A1A2E;
        --bg-sidebar: #16172B;
        --text-primary: #E2E8F0;
        --text-secondary: #94A3B8;
        --text-muted: #64748B;
        --border-color: rgba(108, 99, 255, 0.2);
        --shadow-color: rgba(0, 0, 0, 0.3);
        --input-bg: #1E1E35;
        --hover-bg: rgba(108, 99, 255, 0.08);
        --tab-inactive-bg: #1A1A2E;
        --chart-card-bg: #1A1A2E;
    """
else:
    theme_vars = """
        --bg-page: #F0F2F8;
        --bg-card: #FFFFFF;
        --bg-sidebar: #FFFFFF;
        --text-primary: #2D3436;
        --text-secondary: #636E72;
        --text-muted: #B2BEC3;
        --border-color: #E8E8F0;
        --shadow-color: rgba(108, 99, 255, 0.06);
        --input-bg: #F5F6FA;
        --hover-bg: rgba(108, 99, 255, 0.04);
        --tab-inactive-bg: #F0F0F8;
        --chart-card-bg: #FFFFFF;
    """

st.markdown(f"""
<style>
    /* ─── Google Font ─── */
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap');

    /* ─── Theme Variables ─── */
    :root {{
        {theme_vars}
        --accent: #6C63FF;
        --accent-light: #8B83FF;
        --accent-bg: rgba(108, 99, 255, 0.08);
        --accent-bg-strong: rgba(108, 99, 255, 0.15);
        --success: #00B894;
        --success-bg: rgba(0, 184, 148, 0.1);
        --danger: #FF6B6B;
        --danger-bg: rgba(255, 107, 107, 0.1);
        --warning: #FDCB6E;
        --radius-sm: 8px;
        --radius-md: 12px;
        --radius-lg: 16px;
        --radius-xl: 20px;
        --transition: all 0.25s cubic-bezier(0.4, 0, 0.2, 1);
    }}

    /* ─── Global ─── */
    html, body, [data-testid="stAppViewContainer"] {{
        font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif !important;
        background-color: var(--bg-page) !important;
    }}

    [data-testid="stAppViewContainer"] > section > div {{
        background-color: var(--bg-page) !important;
    }}

    [data-testid="stHeader"] {{
        background: transparent !important;
    }}

    .main .block-container {{
        padding: 1.5rem 2rem 3rem;
        max-width: 1400px;
    }}

    /* ─── Animations ─── */
    @keyframes fadeIn {{
        from {{ opacity: 0; transform: translateY(12px); }}
        to {{ opacity: 1; transform: translateY(0); }}
    }}

    @keyframes slideIn {{
        from {{ opacity: 0; transform: translateX(-10px); }}
        to {{ opacity: 1; transform: translateX(0); }}
    }}

    @keyframes shimmer {{
        0% {{ background-position: -200% 0; }}
        100% {{ background-position: 200% 0; }}
    }}

    /* ─── SIDEBAR ─── */
    [data-testid="stSidebar"] {{
        background: var(--bg-sidebar) !important;
        border-right: 1px solid var(--border-color) !important;
        box-shadow: 2px 0 20px var(--shadow-color) !important;
    }}

    [data-testid="stSidebar"] [data-testid="stSidebarContent"] {{
        padding: 1.25rem 1rem !important;
    }}

    /* Sidebar labels */
    [data-testid="stSidebar"] .stMarkdown p {{
        font-size: 0.82rem !important;
        font-weight: 600 !important;
        color: var(--text-secondary) !important;
        text-transform: uppercase;
        letter-spacing: 0.04em;
        margin-bottom: 0.25rem !important;
    }}

    /* Sidebar selectbox */
    [data-testid="stSidebar"] [data-testid="stSelectbox"] {{
        margin-bottom: 0.5rem;
    }}

    [data-testid="stSidebar"] [data-baseweb="select"] > div {{
        background: var(--input-bg) !important;
        border: 1px solid var(--border-color) !important;
        border-radius: var(--radius-sm) !important;
        font-size: 0.88rem !important;
        transition: var(--transition);
    }}

    [data-testid="stSidebar"] [data-baseweb="select"] > div:hover {{
        border-color: var(--accent) !important;
    }}

    /* Sidebar checkboxes */
    [data-testid="stSidebar"] [data-testid="stCheckbox"] {{
        padding: 0.15rem 0 !important;
    }}

    [data-testid="stSidebar"] [data-testid="stCheckbox"] label span {{
        font-size: 0.88rem !important;
        color: var(--text-primary) !important;
    }}

    /* Sidebar text input */
    [data-testid="stSidebar"] [data-testid="stTextInput"] input {{
        background: var(--input-bg) !important;
        border: 1px solid var(--border-color) !important;
        border-radius: var(--radius-sm) !important;
        font-size: 0.88rem !important;
        color: var(--text-primary) !important;
        transition: var(--transition);
    }}

    [data-testid="stSidebar"] [data-testid="stTextInput"] input:focus {{
        border-color: var(--accent) !important;
        box-shadow: 0 0 0 2px var(--accent-bg) !important;
    }}

    /* Sidebar file uploader */
    [data-testid="stSidebar"] [data-testid="stFileUploader"] {{
        margin-bottom: 1rem;
    }}

    [data-testid="stSidebar"] [data-testid="stFileUploader"] section {{
        background: var(--input-bg) !important;
        border: 2px dashed var(--border-color) !important;
        border-radius: var(--radius-md) !important;
        padding: 0.75rem !important;
        transition: var(--transition);
    }}

    [data-testid="stSidebar"] [data-testid="stFileUploader"] section:hover {{
        border-color: var(--accent) !important;
        background: var(--accent-bg) !important;
    }}

    [data-testid="stSidebar"] [data-testid="stFileUploader"] button {{
        background: var(--accent) !important;
        color: white !important;
        border: none !important;
        border-radius: var(--radius-sm) !important;
        font-weight: 600 !important;
        font-size: 0.82rem !important;
        padding: 0.4rem 1rem !important;
        transition: var(--transition);
    }}

    [data-testid="stSidebar"] [data-testid="stFileUploader"] button:hover {{
        background: var(--accent-light) !important;
        transform: translateY(-1px);
    }}

    /* Sidebar toggle */
    [data-testid="stSidebar"] .stToggle label {{
        font-size: 0.88rem !important;
    }}

    /* Sidebar divider */
    [data-testid="stSidebar"] hr {{
        border-color: var(--border-color) !important;
        margin: 0.75rem 0 !important;
    }}

    /* ─── METRIC CARDS ─── */
    .metric-card {{
        background: var(--bg-card);
        border: 1px solid var(--border-color);
        border-radius: var(--radius-lg);
        padding: 1.5rem 1.25rem;
        text-align: center;
        box-shadow: 0 2px 12px var(--shadow-color);
        transition: var(--transition);
        animation: fadeIn 0.5s ease-out;
    }}

    .metric-card:hover {{
        transform: translateY(-3px);
        box-shadow: 0 8px 30px rgba(108, 99, 255, 0.12);
        border-color: var(--accent);
    }}

    .metric-label {{
        font-size: 0.82rem;
        font-weight: 600;
        color: var(--text-secondary);
        text-transform: uppercase;
        letter-spacing: 0.04em;
        margin-bottom: 0.5rem;
    }}

    .metric-value {{
        font-size: 2.4rem;
        font-weight: 800;
        color: var(--text-primary);
        line-height: 1.1;
    }}

    .metric-value.purple {{
        color: var(--accent);
    }}

    .metric-value.green {{
        color: var(--success);
    }}

    .metric-value.red {{
        color: var(--danger);
    }}

    /* ─── TAB NAVIGATION ─── */
    .stTabs [data-baseweb="tab-list"] {{
        gap: 4px;
        background: var(--bg-card);
        border-radius: var(--radius-md);
        padding: 4px;
        border: 1px solid var(--border-color);
        box-shadow: 0 2px 8px var(--shadow-color);
    }}

    .stTabs [data-baseweb="tab"] {{
        border-radius: var(--radius-sm) !important;
        font-weight: 600 !important;
        font-size: 0.88rem !important;
        color: var(--text-secondary) !important;
        padding: 0.55rem 1.25rem !important;
        transition: var(--transition) !important;
        white-space: nowrap !important;
        height: auto !important;
    }}

    .stTabs [data-baseweb="tab"]:hover {{
        color: var(--accent) !important;
        background: var(--accent-bg) !important;
    }}

    .stTabs [aria-selected="true"] {{
        background: var(--accent) !important;
        color: white !important;
        box-shadow: 0 4px 12px rgba(108, 99, 255, 0.3) !important;
    }}

    .stTabs [data-baseweb="tab-highlight"] {{
        display: none !important;
    }}

    .stTabs [data-baseweb="tab-border"] {{
        display: none !important;
    }}

    /* ─── CONTENT CARDS (Streamlit Container Borders) ─── */
    div[data-testid="stVerticalBlockBorderWrapper"] {{
        background: var(--bg-card) !important;
        border: 1px solid var(--border-color) !important;
        border-radius: var(--radius-lg) !important;
        padding: 1.25rem !important;
        box-shadow: 0 2px 12px var(--shadow-color) !important;
        transition: var(--transition) !important;
        animation: fadeIn 0.5s ease-out !important;
        height: 100% !important;
    }}

    div[data-testid="stVerticalBlockBorderWrapper"]:hover {{
        box-shadow: 0 6px 24px rgba(108, 99, 255, 0.1) !important;
        border-color: var(--accent) !important;
    }}

    .card-title {{
        font-size: 0.95rem;
        font-weight: 700;
        color: var(--text-primary);
        margin-bottom: 0.75rem;
        display: flex;
        align-items: center;
        gap: 0.4rem;
    }}

    /* ─── DATAFRAMES / TABLES ─── */
    [data-testid="stDataFrame"] {{
        border-radius: var(--radius-md) !important;
        border: 1px solid var(--border-color) !important;
        overflow: hidden;
        box-shadow: 0 2px 8px var(--shadow-color);
    }}

    /* ─── DOWNLOAD BUTTON ─── */
    .stDownloadButton > button {{
        background: linear-gradient(135deg, #6C63FF 0%, #8B5CF6 100%) !important;
        color: white !important;
        border: none !important;
        border-radius: var(--radius-sm) !important;
        padding: 0.55rem 1.5rem !important;
        font-weight: 600 !important;
        font-size: 0.85rem !important;
        letter-spacing: 0.01em;
        transition: var(--transition) !important;
        box-shadow: 0 4px 14px rgba(108, 99, 255, 0.25) !important;
    }}

    .stDownloadButton > button:hover {{
        transform: translateY(-2px) !important;
        box-shadow: 0 6px 20px rgba(108, 99, 255, 0.35) !important;
    }}

    .stDownloadButton > button:active {{
        transform: translateY(0) scale(0.98) !important;
    }}

    /* ─── AI INSIGHT BOTTOM CARD ─── */
    .ai-insights-card {{
        background: var(--bg-card);
        border: 1px solid var(--border-color);
        border-radius: var(--radius-lg);
        padding: 1.5rem;
        box-shadow: 0 2px 12px var(--shadow-color);
        animation: fadeIn 0.6s ease-out;
        transition: var(--transition);
    }}

    .ai-insights-card:hover {{
        box-shadow: 0 6px 24px rgba(108, 99, 255, 0.1);
    }}

    .ai-insights-title {{
        font-size: 1rem;
        font-weight: 700;
        color: var(--text-primary);
        margin-bottom: 1rem;
        display: flex;
        align-items: center;
        gap: 0.5rem;
    }}

    .ai-info-box {{
        background: var(--accent-bg);
        border-left: 4px solid var(--accent);
        border-radius: 0 var(--radius-sm) var(--radius-sm) 0;
        padding: 1rem 1.25rem;
        color: var(--text-primary);
        font-size: 0.9rem;
        line-height: 1.65;
        display: flex;
        gap: 0.75rem;
        align-items: flex-start;
    }}

    .ai-info-icon {{
        width: 28px;
        height: 28px;
        min-width: 28px;
        background: var(--accent);
        border-radius: 50%;
        display: flex;
        align-items: center;
        justify-content: center;
        color: white;
        font-size: 0.85rem;
        font-weight: 700;
        margin-top: 2px;
    }}

    /* ─── HEADER ─── */
    .dashboard-header {{
        text-align: center;
        padding: 0.5rem 0 1.5rem;
        animation: fadeIn 0.4s ease-out;
    }}

    .dashboard-title {{
        font-size: 2rem;
        font-weight: 800;
        color: var(--text-primary);
        display: flex;
        align-items: center;
        justify-content: center;
        gap: 0.5rem;
        margin-bottom: 0.25rem;
        letter-spacing: -0.02em;
    }}

    .dashboard-subtitle {{
        font-size: 0.95rem;
        color: var(--text-secondary);
        font-weight: 400;
    }}

    /* ─── EMPTY STATE ─── */
    .empty-state {{
        text-align: center;
        padding: 4rem 2rem;
        background: var(--bg-card);
        border: 2px dashed var(--border-color);
        border-radius: var(--radius-xl);
        margin: 2rem auto;
        max-width: 500px;
        animation: fadeIn 0.5s ease-out;
    }}

    .empty-state-icon {{
        font-size: 3.5rem;
        margin-bottom: 1rem;
        opacity: 0.8;
    }}

    .empty-state-title {{
        font-size: 1.2rem;
        font-weight: 700;
        color: var(--text-primary);
        margin-bottom: 0.5rem;
    }}

    .empty-state-text {{
        font-size: 0.9rem;
        color: var(--text-secondary);
        line-height: 1.5;
    }}

    /* ─── Expanders ─── */
    [data-testid="stExpander"] {{
        background: var(--bg-card) !important;
        border: 1px solid var(--border-color) !important;
        border-radius: var(--radius-md) !important;
        box-shadow: 0 2px 8px var(--shadow-color);
        overflow: hidden;
        transition: var(--transition);
        margin-bottom: 0.75rem;
    }}

    [data-testid="stExpander"]:hover {{
        border-color: var(--accent) !important;
        box-shadow: 0 4px 16px rgba(108, 99, 255, 0.1);
    }}

    [data-testid="stExpander"] summary {{
        font-weight: 600 !important;
        font-size: 0.9rem !important;
        color: var(--text-primary) !important;
    }}

    /* ─── Success Alert ─── */
    .stAlert {{
        border-radius: var(--radius-md) !important;
    }}

    /* ─── Scrollbar ─── */
    ::-webkit-scrollbar {{ width: 6px; height: 6px; }}
    ::-webkit-scrollbar-track {{ background: transparent; }}
    ::-webkit-scrollbar-thumb {{ background: var(--accent); border-radius: 3px; opacity: 0.5; }}
    ::-webkit-scrollbar-thumb:hover {{ opacity: 1; }}

    /* ─── Hide Streamlit branding ─── */
    #MainMenu {{ visibility: hidden; }}
    footer {{ visibility: hidden; }}

    /* ─── Plot containers ─── */
    [data-testid="stPyplot"] {{
        border-radius: var(--radius-md) !important;
        overflow: hidden;
    }}

    /* ─── Column gap fix ─── */
    [data-testid="stHorizontalBlock"] {{
        gap: 1rem;
    }}
</style>
""", unsafe_allow_html=True)

# ─── DARK MODE: Extra overrides for Streamlit internals ───
if st.session_state.dark_mode:
    matplotlib.rcParams.update({
        'figure.facecolor': '#1A1A2E',
        'axes.facecolor': '#1A1A2E',
        'axes.edgecolor': '#3A3A5C',
        'axes.labelcolor': '#E2E8F0',
        'text.color': '#E2E8F0',
        'xtick.color': '#94A3B8',
        'ytick.color': '#94A3B8',
        'grid.color': '#2A2A45',
        'axes.titlecolor': '#E2E8F0',
    })
    st.markdown("""
    <style>
        /* ─── Dark: Page & Container Backgrounds ─── */
        html, body,
        [data-testid="stAppViewContainer"],
        [data-testid="stAppViewContainer"] > section,
        [data-testid="stAppViewContainer"] > section > div,
        .main, .main .block-container {
            background-color: #0F0F1A !important;
            color: #E2E8F0 !important;
        }

        [data-testid="stHeader"] {
            background: #0F0F1A !important;
        }

        /* ─── Dark: Sidebar ─── */
        [data-testid="stSidebar"],
        [data-testid="stSidebar"] > div {
            background: #16172B !important;
            border-right: 1px solid rgba(108, 99, 255, 0.15) !important;
        }

        [data-testid="stSidebar"] p,
        [data-testid="stSidebar"] label,
        [data-testid="stSidebar"] span {
            color: #C4C9D4 !important;
        }

        /* ─── Dark: Inputs (selectbox, text, file uploader) ─── */
        [data-baseweb="select"] > div,
        [data-baseweb="input"] > div,
        [data-testid="stTextInput"] input,
        [data-testid="stSelectbox"] [data-baseweb="select"] > div {
            background: #1E1E35 !important;
            border-color: rgba(108, 99, 255, 0.2) !important;
            color: #E2E8F0 !important;
        }

        [data-baseweb="popover"],
        [data-baseweb="menu"],
        [data-baseweb="select"] [role="listbox"],
        [data-baseweb="select"] ul {
            background: #1E1E35 !important;
            border-color: rgba(108, 99, 255, 0.2) !important;
        }

        [data-baseweb="menu"] li,
        [data-baseweb="select"] [role="option"] {
            color: #E2E8F0 !important;
        }

        [data-baseweb="menu"] li:hover,
        [data-baseweb="select"] [role="option"]:hover {
            background: rgba(108, 99, 255, 0.15) !important;
        }

        /* ─── Dark: File Uploader ─── */
        [data-testid="stFileUploader"] section {
            background: #1E1E35 !important;
            border-color: rgba(108, 99, 255, 0.2) !important;
        }

        [data-testid="stFileUploader"] small,
        [data-testid="stFileUploader"] span {
            color: #94A3B8 !important;
        }

        /* ─── Dark: Checkboxes ─── */
        [data-testid="stCheckbox"] label span {
            color: #E2E8F0 !important;
        }

        /* ─── Dark: Dataframes / Tables ─── */
        [data-testid="stDataFrame"],
        [data-testid="stDataFrame"] > div {
            background: #1A1A2E !important;
            border-color: rgba(108, 99, 255, 0.15) !important;
        }

        /* glide-data-grid (Streamlit's table renderer) */
        [data-testid="stDataFrame"] canvas + div,
        .dvn-scroller {
            background: #1A1A2E !important;
        }

        /* ─── Dark: Tab bar ─── */
        .stTabs [data-baseweb="tab-list"] {
            background: #1A1A2E !important;
            border-color: rgba(108, 99, 255, 0.15) !important;
        }

        .stTabs [data-baseweb="tab"] {
            color: #94A3B8 !important;
        }

        .stTabs [data-baseweb="tab"]:hover {
            color: #A78BFA !important;
            background: rgba(108, 99, 255, 0.1) !important;
        }

        .stTabs [aria-selected="true"] {
            background: #6C63FF !important;
            color: white !important;
        }

        /* ─── Dark: Expanders ─── */
        [data-testid="stExpander"] {
            background: #1A1A2E !important;
            border-color: rgba(108, 99, 255, 0.15) !important;
        }

        [data-testid="stExpander"] summary {
            color: #E2E8F0 !important;
        }

        [data-testid="stExpander"] [data-testid="stMarkdownContainer"] p {
            color: #C4C9D4 !important;
        }

        /* ─── Dark: Alerts ─── */
        [data-testid="stAlert"] {
            background: rgba(108, 99, 255, 0.08) !important;
            color: #E2E8F0 !important;
        }

        .stAlert p, .stAlert span {
            color: #E2E8F0 !important;
        }

        /* ─── Dark: General text ─── */
        .stMarkdown, .stMarkdown p,
        h1, h2, h3, h4, h5, h6,
        [data-testid="stMarkdownContainer"] p,
        [data-testid="stMarkdownContainer"] li {
            color: #E2E8F0 !important;
        }

        /* ─── Dark: Toggle / Widget labels ─── */
        .stToggle label, .stToggle span {
            color: #E2E8F0 !important;
        }

        /* ─── Dark: Metric cards text ─── */
        .metric-label { color: #94A3B8 !important; }
        .metric-value { color: #E2E8F0 !important; }
        .metric-value.purple { color: #A78BFA !important; }
        .metric-value.green { color: #34D399 !important; }
        .metric-value.red { color: #F87171 !important; }

        .metric-card, div[data-testid="stVerticalBlockBorderWrapper"], .ai-insights-card {
            background: #1A1A2E !important;
            border-color: rgba(108, 99, 255, 0.15) !important;
        }

        /* ─── Dark: AI info box ─── */
        .ai-info-box {
            background: rgba(108, 99, 255, 0.1) !important;
            color: #E2E8F0 !important;
        }

        .ai-insights-title, .card-title {
            color: #E2E8F0 !important;
        }

        /* ─── Dark: Dashboard header ─── */
        .dashboard-title { color: #E2E8F0 !important; }
        .dashboard-subtitle { color: #94A3B8 !important; }

        /* ─── Dark: Empty state ─── */
        .empty-state {
            background: #1A1A2E !important;
            border-color: rgba(108, 99, 255, 0.2) !important;
        }
        .empty-state-title { color: #E2E8F0 !important; }
        .empty-state-text { color: #94A3B8 !important; }

        /* ─── Dark: Scrollbar ─── */
        ::-webkit-scrollbar-track { background: #0F0F1A !important; }

        /* ─── Dark: Download button ─── */
        .stDownloadButton > button {
            background: linear-gradient(135deg, #6C63FF 0%, #8B5CF6 100%) !important;
        }

        /* ─── Dark: Pyplot background ─── */
        [data-testid="stPyplot"] {
            background: #1A1A2E !important;
            border-color: rgba(108, 99, 255, 0.15) !important;
        }
    </style>
    """, unsafe_allow_html=True)
else:
    matplotlib.rcParams.update({
        'figure.facecolor': 'white',
        'axes.facecolor': 'white',
        'axes.edgecolor': '#E0E0E0',
        'axes.labelcolor': '#2D3436',
        'text.color': '#2D3436',
        'xtick.color': '#636E72',
        'ytick.color': '#636E72',
        'grid.color': '#E0E0E0',
        'axes.titlecolor': '#2D3436',
    })


# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# 📁 SIDEBAR
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
with st.sidebar:
    # Upload CSV
    st.markdown("**📤 Upload CSV**")
    uploaded_file = st.file_uploader("Browse files", type=["csv"], label_visibility="collapsed")

    selected_semester = "All Semesters"

    selected_grades = []

    skill_search = ""

    st.markdown("---")

    # Theme toggle
    st.toggle("🌗 Toggle Theme", key="dark_mode")


# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# 🏠 HEADER
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
st.markdown("""
<div class="dashboard-header">
    <div class="dashboard-title">🎓 Placement Dashboard</div>
    <div class="dashboard-subtitle">Analyze student performance, skills & placement chances</div>
</div>
""", unsafe_allow_html=True)


# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# 📊 MAIN DASHBOARD
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
if uploaded_file is not None:
    df = pd.read_csv(uploaded_file, quotechar='"')

    assistant = DataAssistant()
    assistant.load_data(df)
    assistant.clean_data()

    # ─── Apply sidebar filters for display ───
    filtered_data = assistant.data.copy()

    if selected_semester != "All Semesters":
        try:
            filtered_data = filtered_data[filtered_data["Semester"] == int(selected_semester)]
        except ValueError:
            filtered_data = filtered_data[filtered_data["Semester"].astype(str) == selected_semester]

    if selected_grades:
        filtered_data = filtered_data[filtered_data["Grades"].isin(selected_grades)]

    if skill_search.strip():
        filtered_data = filtered_data[
            filtered_data["Skill_Learned"].str.contains(skill_search.strip(), case=False, na=False)
        ]

    # ─── Eligibility (on full data, as original) ───
    eligibility = assistant.check_placement_eligibility()
    eligibility_df = pd.DataFrame(eligibility, columns=["Name", "CGPA", "Skill_Count", "Placement_Status"])

    # ─── Stats ───
    avg_cgpa = assistant.data["CGPA"].mean()
    total = len(eligibility_df)
    high_chance = eligibility_df[eligibility_df["Placement_Status"] == "Placement chance High"].shape[0]
    low_chance = eligibility_df[eligibility_df["Placement_Status"] == "Placement chance Low"].shape[0]
    high_pct = round((high_chance / total) * 100) if total > 0 else 0
    low_pct = round((low_chance / total) * 100) if total > 0 else 0

    # ━━━ METRIC CARDS ━━━
    mc1, mc2, mc3 = st.columns(3)
    with mc1:
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-label">Average CGPA</div>
            <div class="metric-value purple">{avg_cgpa:.2f}</div>
        </div>
        """, unsafe_allow_html=True)
    with mc2:
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-label">High Placement Chance</div>
            <div class="metric-value green">{high_pct}%</div>
        </div>
        """, unsafe_allow_html=True)
    with mc3:
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-label">Low Placement Chance</div>
            <div class="metric-value red">{low_pct}%</div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # ━━━ TABS ━━━
    tab_data, tab_viz, tab_ai = st.tabs(["📊 Data", "📊 Visualizations", "🤖 AI Insights"])

    # ─── DATA TAB ───
    with tab_data:
        st.markdown("<br>", unsafe_allow_html=True)
        t_col1, t_col2, t_col3 = st.columns([2, 2, 2])

        with t_col1:
            with st.container(border=True):
                st.markdown('<div class="card-title">📋 CGPA by Semester</div>', unsafe_allow_html=True)
                display_cols = ["Name", "Semester", "CGPA", "Grades", "Skill_Learned"]
                st.dataframe(
                    filtered_data[display_cols].head(10),
                    use_container_width=True,
                    height=300,
                )
                # Download filtered data
                csv_data = filtered_data.to_csv(index=False).encode('utf-8')
                st.download_button(
                    "📥 Download Data",
                    csv_data,
                    file_name="placement_data.csv",
                    mime="text/csv",
                    use_container_width=False,
                )

        with t_col2:
            with st.container(border=True):
                st.markdown('<div class="card-title">📊 Top Skills Trends</div>', unsafe_allow_html=True)
                st.pyplot(assistant.plot_trending_skills())

        with t_col3:
            with st.container(border=True):
                st.markdown('<div class="card-title">📈 Placement Outcomes</div>', unsafe_allow_html=True)
                st.pyplot(assistant.plot_placement_pie())

    # ─── VISUALIZATIONS TAB ───
    with tab_viz:
        st.markdown("<br>", unsafe_allow_html=True)
        v_col1, v_col2 = st.columns(2)
        with v_col1:
            with st.container(border=True):
                st.markdown('<div class="card-title">📊 CGPA by Semester</div>', unsafe_allow_html=True)
                st.pyplot(assistant.plot_cgpa_by_semester())
        with v_col2:
            with st.container(border=True):
                st.markdown('<div class="card-title">📊 Grades Distribution</div>', unsafe_allow_html=True)
                st.pyplot(assistant.plot_grades_distribution())

        st.markdown("<br>", unsafe_allow_html=True)

        v_col3, v_col4 = st.columns(2)
        with v_col3:
            with st.container(border=True):
                st.markdown('<div class="card-title">📊 Trending Skills</div>', unsafe_allow_html=True)
                st.pyplot(assistant.plot_trending_skills())
        with v_col4:
            with st.container(border=True):
                st.markdown('<div class="card-title">📊 Placement Distribution</div>', unsafe_allow_html=True)
                st.pyplot(assistant.plot_placement_pie())

    # ─── AI INSIGHTS TAB ───
    with tab_ai:
        st.markdown("<br>", unsafe_allow_html=True)
        try:
            with st.spinner("🤖 Generating AI insights... Please wait"):
                ai_insight = assistant.generate_ai_insight()
        except Exception as e:
            ai_insight = None
            st.warning("⚠️ This model is currently experiencing high demand. Please try again later.")

        if ai_insight:
            st.markdown(f"""
            <div class="ai-insights-card">
                <div class="ai-insights-title">🤖 Gemini AI Analysis</div>
                <div class="ai-info-box">
                    <div class="ai-info-icon">i</div>
                    <div>{ai_insight}</div>
                </div>
            </div>
            """, unsafe_allow_html=True)



    # ─── Sample data download (accessible via sidebar when data is loaded) ───
    with st.sidebar:
        st.markdown("---")
        with open("sample_data.csv", "rb") as f:
            st.download_button(
                "📥 Download Sample Data",
                f,
                file_name="sample_data.csv",
                mime="text/csv",
                use_container_width=True,
            )

else:
    # ─── Empty state: No file uploaded ───
    st.markdown("""
    <div class="empty-state">
        <div class="empty-state-icon">📂</div>
        <div class="empty-state-title">No Data Uploaded</div>
        <div class="empty-state-text">
            Upload a CSV file from the sidebar to start analyzing<br>
            student performance and placement chances.
        </div>
    </div>
    """, unsafe_allow_html=True)

    # Sample data download when no data loaded
    st.markdown("<br>", unsafe_allow_html=True)
    scol1, scol2, scol3 = st.columns([1, 1, 1])
    with scol2:
        with open("sample_data.csv", "rb") as f:
            st.download_button(
                "📥 Download Sample Data",
                f,
                file_name="sample_data.csv",
                mime="text/csv",
                use_container_width=True,
            )
