import streamlit as st
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import warnings
warnings.filterwarnings("ignore")

#  1. PAGE CONFIGURATION & THEME SETUP

st.set_page_config(
    page_title="WeatherLens Analytics",
    page_icon="🌤️",
    layout="wide",
    initial_sidebar_state="expanded",
    menu_items={
        "About": "WeatherLens Analytics Dashboard v2.0",
    }
)

# THEME CONFIGURATION
THEME = {
    "bg_primary": "#0b0f1a",
    "bg_secondary": "#111827",
    "bg_tertiary": "#1a2236",
    "accent_cyan": "#22d3ee",
    "accent_amber": "#fbbf24",
    "accent_rose": "#fb7185",
    "accent_lime": "#a3e635",
    "accent_violet": "#a78bfa",
    "accent_green": "#34d399",
    "text_primary": "#f1f5f9",
    "text_secondary": "#94a3b8",
    "text_muted": "#64748b",
    "border": "rgba(255,255,255,0.07)",
}

PALETTE = [
    "#22d3ee", "#fbbf24", "#fb7185", "#a3e635", "#a78bfa",
    "#34d399", "#f97316", "#60a5fa", "#e879f9", "#facc15"
]


# CUSTOM CSS STYLING


st.markdown(f"""
<style>
@import url('https://fonts.googleapis.com/css2?family=Syne:wght@400;600;700;800&family=Inter:wght@300;400;500;600;700&display=swap');

:root {{
    --bg-primary: {THEME['bg_primary']};
    --bg-secondary: {THEME['bg_secondary']};
    --accent-cyan: {THEME['accent_cyan']};
    --accent-amber: {THEME['accent_amber']};
    --text-primary: {THEME['text_primary']};
    --text-secondary: {THEME['text_secondary']};
}}

* {{ margin: 0; padding: 0; box-sizing: border-box; }}

html, body, [data-testid="stAppViewContainer"] {{
    background: var(--bg-primary) !important;
    color: var(--text-primary) !important;
    font-family: 'Inter', -apple-system, sans-serif;
}}

[data-testid="stSidebar"] {{
    background: linear-gradient(180deg, #0d1321 0%, #0f1628 100%) !important;
    border-right: 1px solid {THEME['border']};
}}

[data-testid="stHeader"] {{ background: transparent !important; }}

h1, h2, h3, h4, h5 {{ font-family: 'Syne', sans-serif !important; letter-spacing: -0.02em; }}

/* ── KPI Cards ── */
.kpi-card {{
    background: linear-gradient(135deg, {THEME['bg_secondary']}, {THEME['bg_tertiary']});
    border: 1px solid {THEME['border']};
    border-radius: 14px;
    padding: 24px;
    position: relative;
    overflow: hidden;
    transition: all 0.3s cubic-bezier(0.34, 1.56, 0.64, 1);
    margin: 10px 8px;
}}

.kpi-card:hover {{
    transform: translateY(-6px);
    border-color: var(--accent-cyan);
    box-shadow: 0 20px 40px rgba(34, 211, 238, 0.1);
}}

.kpi-card::before {{
    content: '';
    position: absolute;
    top: 0;
    left: 0;
    right: 0;
    height: 3px;
    border-radius: 14px 14px 0 0;
}}

.kpi-card.cyan::before {{ background: linear-gradient(90deg, var(--accent-cyan), transparent); }}
.kpi-card.amber::before {{ background: linear-gradient(90deg, var(--accent-amber), transparent); }}
.kpi-card.rose::before {{ background: linear-gradient(90deg, {THEME['accent_rose']}, transparent); }}
.kpi-card.lime::before {{ background: linear-gradient(90deg, {THEME['accent_lime']}, transparent); }}
.kpi-card.violet::before {{ background: linear-gradient(90deg, {THEME['accent_violet']}, transparent); }}
.kpi-card.green::before {{ background: linear-gradient(90deg, {THEME['accent_green']}, transparent); }}

.kpi-icon {{ font-size: 32px; margin-bottom: 12px; }}
.kpi-label {{ 
    font-size: 11px; 
    text-transform: uppercase; 
    letter-spacing: 0.15em;
    color: var(--text-secondary); 
    font-weight: 700; 
    margin-bottom: 8px; 
}}
.kpi-value {{ 
    font-family: 'Syne', sans-serif; 
    font-size: 32px; 
    font-weight: 800;
    color: var(--text-primary); 
    line-height: 1.2; 
    margin-bottom: 6px;
}}
.kpi-sub {{ 
    font-size: 12px; 
    color: var(--text-secondary); 
    margin-top: 6px;
}}
.kpi-trend {{ 
    position: absolute; 
    top: 24px; 
    right: 24px; 
    font-size: 20px; 
    opacity: 0.6;
}}

/* ── Section Headers ── */
.section-header {{
    font-family: 'Syne', sans-serif;
    font-size: 18px;
    font-weight: 800;
    color: var(--text-primary);
    border-left: 3px solid var(--accent-cyan);
    padding-left: 14px;
    margin: 28px 0 20px;
    letter-spacing: -0.01em;
}}

/* ── Insight Cards ── */
.insight-box {{
    background: linear-gradient(135deg, {THEME['bg_secondary']}, {THEME['bg_tertiary']});
    border: 1px solid {THEME['border']};
    border-radius: 12px;
    padding: 20px;
    margin-bottom: 14px;
    font-size: 14px;
    line-height: 1.7;
    color: var(--text-secondary);
    transition: all 0.2s ease;
}}

.insight-box:hover {{
    border-color: var(--accent-cyan);
}}

.insight-box strong {{ color: var(--text-primary); font-weight: 700; }}
.insight-highlight {{ color: var(--accent-cyan); font-weight: 700; }}

/* ── Tabs ── */
.stTabs [data-baseweb="tab-list"] {{
    background: {THEME['bg_secondary']} !important;
    border-radius: 12px;
    padding: 4px;
    gap: 4px;
    border: 1px solid {THEME['border']};
}}

.stTabs [data-baseweb="tab"] {{
    background: transparent !important;
    color: var(--text-secondary) !important;
    border-radius: 8px !important;
    font-family: 'Inter', sans-serif;
    font-size: 13px;
    font-weight: 600;
    padding: 10px 18px !important;
    transition: all 0.2s ease;
}}

.stTabs [aria-selected="true"] {{
    background: var(--accent-cyan) !important;
    color: {THEME['bg_primary']} !important;
    font-weight: 800 !important;
}}

/* ── Inputs ── */
.stSelectbox label, .stMultiselect label, .stSlider label,
.stDateInput label {{ 
    color: var(--text-secondary) !important; 
    font-size: 12px !important; 
    font-weight: 700 !important;
    text-transform: uppercase;
    letter-spacing: 0.1em;
}}

/* ── Buttons ── */
.stDownloadButton > button {{
    background: linear-gradient(135deg, var(--accent-cyan), #0e7490) !important;
    color: {THEME['bg_primary']} !important;
    border: none !important;
    border-radius: 8px !important;
    font-weight: 700 !important;
    transition: all 0.3s ease;
}}

.stDownloadButton > button:hover {{
    transform: translateY(-2px);
    box-shadow: 0 8px 20px rgba(34, 211, 238, 0.3) !important;
}}

/* ── Layout ── */
.block-container {{ padding-top: 2rem !important; padding-bottom: 1rem !important; }}
footer {{ visibility: hidden; }}

/* ── Empty States ── */
.empty-state {{
    text-align: center;
    padding: 60px 40px;
    background: {THEME['bg_secondary']};
    border: 2px dashed {THEME['border']};
    border-radius: 16px;
    margin: 40px 0;
}}

.empty-state-icon {{ font-size: 64px; margin-bottom: 16px; }}
.empty-state-title {{ 
    font-family: 'Syne', sans-serif;
    font-size: 22px; 
    font-weight: 800; 
    color: var(--text-primary);
    margin-bottom: 10px;
}}

.empty-state-desc {{ 
    font-size: 14px; 
    color: var(--text-secondary); 
    max-width: 400px;
    margin: 0 auto;
}}

/* ── Metric Container ── */
div[data-testid="metric-container"] {{ display: none; }}

/* ── Responsive ── */
@media (max-width: 768px) {{
    .kpi-card {{ padding: 18px; }}
    .kpi-icon {{ font-size: 24px; }}
    .kpi-value {{ font-size: 24px; }}
    .section-header {{ font-size: 16px; }}
}}
</style>
""", unsafe_allow_html=True)

#  2. SESSION STATE INITIALIZATION



def init_session_state():
    """Initialize all session state variables."""
    defaults = {
        "page": "collection",
        "weather_df": None,
        "processed_df": None,
        "show_filters": True
    }
    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value
# Initialize session state
init_session_state()

#  3. UTILITY FUNCTIONS


@st.cache_data(ttl=3600)
def hex_to_rgb(hex_color: str) -> tuple:
    """Convert hex color to RGB tuple."""
    hex_color = hex_color.lstrip('#')
    return tuple(int(hex_color[i:i+2], 16) for i in (0, 2, 4))

#  4. DATA PROCESSING MODULE

import plotly.express as px
import plotly.graph_objects as go
from scipy import stats
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
from sklearn.ensemble import IsolationForest

@st.cache_data
def preprocess_weather_data(df: pd.DataFrame) -> pd.DataFrame:
    """
    Comprehensive feature engineering for weather data.
    """
    df = df.copy()
    
    
    # DATE & TIME FEATURES
    
    df["date"] = pd.to_datetime(df["date"], errors="coerce")
    df = df.dropna(subset=["date"]).sort_values("date").reset_index(drop=True)
    
    df["year"] = df["date"].dt.year
    df["month"] = df["date"].dt.month
    df["day"] = df["date"].dt.day
    df["week"] = df["date"].dt.isocalendar().week
    df["weekday"] = df["date"].dt.day_name()
    df["weekday_num"] = df["date"].dt.weekday
    
    month_map = {
        1:"Jan", 2:"Feb", 3:"Mar", 4:"Apr", 5:"May", 6:"Jun",
        7:"Jul", 8:"Aug", 9:"Sep", 10:"Oct", 11:"Nov", 12:"Dec"
    }
    df["month_name"] = df["month"].map(month_map)
    
  
    # SEASON MAPPING

    season_map = {
        12:"Winter", 1:"Winter", 2:"Winter",
        3:"Spring", 4:"Spring", 5:"Spring",
        6:"Summer", 7:"Summer", 8:"Summer",
        9:"Autumn", 10:"Autumn", 11:"Autumn"
    }
    df["season"] = df["month"].map(season_map)
    

    # TEMPERATURE FEATURES
  
    df["temp_range"] = (
        df.get("temperature_2m_max", 0) - df.get("temperature_2m_min", 0)
    )
    
    # ─────────────────────────────────────────────────────────
    # RAINFALL CATEGORIES
    # ─────────────────────────────────────────────────────────
    df["rain_category"] = pd.cut(
        df.get("rain_sum", 0),
        bins=[-0.1, 0, 2, 10, 30, 999999],
        labels=["None", "Light", "Moderate", "Heavy", "Extreme"],
        include_lowest=True
    )
    
    # ─────────────────────────────────────────────────────────
    # WIND CATEGORIES
    # ─────────────────────────────────────────────────────────
    df["wind_category"] = pd.cut(
        df.get("wind_speed_10m_max", 0),
        bins=[-0.1, 10, 20, 35, 55, 999999],
        labels=["Calm", "Breeze", "Moderate", "Strong", "Storm"],
        include_lowest=True
    )
    
    # ─────────────────────────────────────────────────────────
    # DAYLIGHT FEATURES
    # ─────────────────────────────────────────────────────────
    if "daylight_duration" in df.columns:
        df["daylight_hours"] = df["daylight_duration"] / 3600
    else:
        df["daylight_hours"] = 12
    
    # ─────────────────────────────────────────────────────────
    # FILL MISSING VALUES
    # ─────────────────────────────────────────────────────────
    numeric_cols = df.select_dtypes(include=[np.number]).columns
    for col in numeric_cols:
        if df[col].isnull().sum() > 0:
            df[col] = df.groupby("city", observed=True)[col].transform(
                lambda x: x.fillna(x.median())
            )
            df[col] = df[col].fillna(df[col].median())
    
    return df

# ═══════════════════════════════════════════════════════════════════════════════
#  5. PLOTLY CHART STYLING
# ═══════════════════════════════════════════════════════════════════════════════

def apply_chart_style(fig, height=450, title="", showlegend=True):
    """Apply professional styling to Plotly charts."""
    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        height=height,
        hovermode="x unified",
        showlegend=showlegend,
        legend=dict(
            bgcolor="rgba(0,0,0,0)",
            bordercolor=THEME["border"],
            borderwidth=1,
            font=dict(size=11, color=THEME["text_secondary"]),
            yanchor="top",
            y=0.99,
            xanchor="right",
            x=0.99
        ),
        font=dict(
            family="Inter",
            color=THEME["text_secondary"],
            size=11
        ),
        xaxis=dict(
            gridcolor="rgba(255,255,255,0.03)",
            zerolinecolor="rgba(255,255,255,0.05)",
            showgrid=True,
            zeroline=False
        ),
        yaxis=dict(
            gridcolor="rgba(255,255,255,0.03)",
            zerolinecolor="rgba(255,255,255,0.05)",
            showgrid=True,
            zeroline=False
        ),
        margin=dict(l=50, r=20, t=60 if title else 30, b=50),
    )
    
    if title:
        fig.update_layout(
            title=dict(
                text=title,
                font=dict(family="Syne", size=18, color=THEME["text_primary"], ),
                x=0.02,
                xanchor="left",
                y=0.98,
                yanchor="top"
            ),
            margin=dict(l=50, r=20, t=80, b=50)
        )
    
    return fig

# ═══════════════════════════════════════════════════════════════════════════════
#  6. KPI CARDS COMPONENT
# ═══════════════════════════════════════════════════════════════════════════════

def render_kpi_cards(df: pd.DataFrame):
    """Render KPI cards with custom styling."""
    
    # Prevent division by zero
    if df.empty or df.get("temperature_2m_mean") is None:
        st.warning("⚠️ Insufficient data for KPI calculation")
        return
    
    kpis = [
        {
            "icon": "🌡",
            "label": "Avg Temperature",
            "value": f"{df['temperature_2m_mean'].mean():.1f}°C",
            "color": "cyan",
            "sub": f"Range: {df['temperature_2m_mean'].min():.1f}–{df['temperature_2m_mean'].max():.1f}°C",
            "trend": "▲" if df['temperature_2m_mean'].iloc[-1] > df['temperature_2m_mean'].iloc[0] else "▼"
        },
        {
            "icon": "🌧",
            "label": "Total Rainfall",
            "value": f"{df['rain_sum'].sum():.1f} mm",
            "color": "amber",
            "sub": f"Avg: {df['rain_sum'].mean():.1f} mm/day",
            "trend": "▲" if df['rain_sum'].mean() > 2 else "▼"
        },
        {
            "icon": "💨",
            "label": "Avg Wind Speed",
            "value": f"{df['wind_speed_10m_max'].mean():.1f} km/h",
            "color": "rose",
            "sub": f"Peak: {df['wind_speed_10m_max'].max():.1f} km/h",
            "trend": "▲"
        },
        {
            "icon": "👁",
            "label": "Avg Visibility",
            "value": f"{df['visibility_mean'].mean()/1000:.1f} km",
            "color": "lime",
            "sub": f"Min: {df['visibility_mean'].min()/1000:.1f} km",
            "trend": "▼"
        },
        {
            "icon": "☀",
            "label": "Max UV Index",
            "value": f"{df['uv_index_max'].max():.1f}",
            "color": "amber",
            "sub": f"Avg: {df['uv_index_max'].mean():.1f}",
            "trend": "▲" if df['uv_index_max'].max() > 7 else "~"
        },
        {
            "icon": "🔵",
            "label": "Avg Pressure",
            "value": f"{df['pressure_msl_mean'].mean():.0f} hPa",
            "color": "violet",
            "sub": f"Std Dev: {df['pressure_msl_mean'].std():.1f}",
            "trend": "~"
        },
        {
            "icon": "⏱",
            "label": "Precip Hours",
            "value": f"{df['precipitation_hours'].sum():.0f} h",
            "color": "cyan",
            "sub": f"{df['precipitation_hours'].mean():.1f} h/day",
            "trend": "▲" if df['precipitation_hours'].mean() > 2 else "▼"
        },
        {
            "icon": "📅",
            "label": "Days in Range",
            "value": f"{(df['date'].max() - df['date'].min()).days + 1}",
            "color": "green",
            "sub": f"{df['date'].min().strftime('%Y-%m-%d')} to {df['date'].max().strftime('%Y-%m-%d')}",
            "trend": "→"
        },
    ]
    
    # Render in responsive grid
    cols_per_row = 4 if st.session_state.get("sidebar_expanded", True) else 2
    
    for i in range(0, len(kpis), cols_per_row):
        cols = st.columns(cols_per_row)
        for j, col in enumerate(cols):
            if i + j >= len(kpis):
                break
            kpi = kpis[i + j]
            with col:
                st.markdown(f"""
                <div class="kpi-card {kpi['color']}">
                    <div class="kpi-trend">{kpi['trend']}</div>
                    <div class="kpi-icon">{kpi['icon']}</div>
                    <div class="kpi-label">{kpi['label']}</div>
                    <div class="kpi-value">{kpi['value']}</div>
                    <div class="kpi-sub">{kpi['sub']}</div>
                </div>
                """, unsafe_allow_html=True)

# ═══════════════════════════════════════════════════════════════════════════════
#  7. SIDEBAR NAVIGATION
# ═══════════════════════════════════════════════════════════════════════════════

def render_sidebar_header():
    """Render sidebar branding."""
    st.sidebar.markdown(f"""
    <div style="padding: 16px 0; border-bottom: 1px solid {THEME['border']}; margin-bottom: 24px;">
        <div style="display: flex; align-items: center; gap: 12px; margin-bottom: 8px;">
            <div style="font-size: 32px;">🌤️</div>
            <div style="font-family: 'Syne', sans-serif; font-size: 20px; font-weight: 800;
                        background: linear-gradient(135deg, {THEME['accent_cyan']}, {THEME['accent_violet']});
                        -webkit-background-clip: text;
                        -webkit-text-fill-color: transparent;
                        background-clip: text;">
                WeatherLens
            </div>
        </div>
        <div style="font-size: 11px; color: {THEME['text_muted']}; font-weight: 600; text-transform: uppercase; letter-spacing: 0.1em;">
            Analytics Dashboard
        </div>
    </div>
    """, unsafe_allow_html=True)

def render_page_navigation():
    """Render page navigation buttons."""
    st.sidebar.markdown("### 📍 Navigation")
    
    col1, col2 = st.sidebar.columns(2)
    with col1:
        if st.button(
            "🌍 Collect Data",
            use_container_width=True,
            key="nav_collection",
            help="Fetch weather data from API"
        ):
            st.session_state.page = "collection"
            st.rerun()
    
    with col2:
        if st.button(
            "📊 Analyze",
            use_container_width=True,
            key="nav_analysis",
            help="View analytics & insights"
        ):
            if st.session_state.weather_df is not None:
                st.session_state.page = "analysis"
                st.rerun()
            else:
                st.warning("⚠️ Please collect data first")

    st.sidebar.divider()

# ═══════════════════════════════════════════════════════════════════════════════
#  8. PAGE 1: DATA COLLECTION
# ═══════════════════════════════════════════════════════════════════════════════

import openmeteo_requests
import requests_cache
from retry_requests import retry
from geopy.geocoders import Nominatim

# API Setup
cache_session = requests_cache.CachedSession('.cache', expire_after=3600)
retry_session = retry(cache_session, retries=5, backoff_factor=0.2)
openmeteo = openmeteo_requests.Client(session=retry_session)

@st.cache_data
def get_coordinates(city_name):
    """Get city coordinates via geopy."""
    try:
        geolocator = Nominatim(user_agent="weather_dashboard_v2")
        location = geolocator.geocode(city_name, timeout=10)
        return (location.latitude, location.longitude) if location else (None, None)
    except Exception as e:
        st.warning(f"⚠️ Could not geocode {city_name}: {str(e)}")
        return None, None

@st.cache_data
def fetch_weather_data(cities: list, start_date: pd.Timestamp, end_date: pd.Timestamp) -> pd.DataFrame:
    """Fetch weather data from Open-Meteo API."""
    
    latitudes, longitudes, valid_cities = [], [], []
    
    # Get coordinates
    for city in cities:
        lat, lon = get_coordinates(city)
        if lat and lon:
            latitudes.append(lat)
            longitudes.append(lon)
            valid_cities.append(city)
    
    if not valid_cities:
        return pd.DataFrame()
    
    # API parameters
    url = "https://historical-forecast-api.open-meteo.com/v1/forecast"
    params = {
        "latitude": latitudes,
        "longitude": longitudes,
        "start_date": start_date.strftime("%Y-%m-%d"),
        "end_date": end_date.strftime("%Y-%m-%d"),
        "daily": [
            "temperature_2m_max", "temperature_2m_min", "temperature_2m_mean",
            "daylight_duration", "rain_sum", "wind_speed_10m_max", "wind_gusts_10m_max",
            "precipitation_hours", "precipitation_probability_max", "uv_index_max",
            "apparent_temperature_mean", "pressure_msl_mean", "surface_pressure_mean",
            "visibility_mean"
        ],
        "timezone": "auto"
    }
    
    # Fetch data
    try:
        responses = openmeteo.weather_api(url, params=params)
        all_dataframes = []
        
        for i, response in enumerate(responses):
            daily = response.Daily()
            
            daily_data = {
                "date": pd.date_range(
                    start=pd.to_datetime(daily.Time(), unit="s", utc=True),
                    end=pd.to_datetime(daily.TimeEnd(), unit="s", utc=True),
                    freq=pd.Timedelta(seconds=daily.Interval()),
                    inclusive="left"
                ),
                "temperature_2m_max": daily.Variables(0).ValuesAsNumpy(),
                "temperature_2m_min": daily.Variables(1).ValuesAsNumpy(),
                "temperature_2m_mean": daily.Variables(2).ValuesAsNumpy(),
                "daylight_duration": daily.Variables(3).ValuesAsNumpy(),
                "rain_sum": daily.Variables(4).ValuesAsNumpy(),
                "wind_speed_10m_max": daily.Variables(5).ValuesAsNumpy(),
                "wind_gusts_10m_max": daily.Variables(6).ValuesAsNumpy(),
                "precipitation_hours": daily.Variables(7).ValuesAsNumpy(),
                "precipitation_probability_max": daily.Variables(8).ValuesAsNumpy(),
                "uv_index_max": daily.Variables(9).ValuesAsNumpy(),
                "apparent_temperature_mean": daily.Variables(10).ValuesAsNumpy(),
                "pressure_msl_mean": daily.Variables(11).ValuesAsNumpy(),
                "surface_pressure_mean": daily.Variables(12).ValuesAsNumpy(),
                "visibility_mean": daily.Variables(13).ValuesAsNumpy(),
            }
            
            df_city = pd.DataFrame(daily_data)
            df_city["city"] = valid_cities[i]
            df_city["latitude"] = latitudes[i]
            df_city["longitude"] = longitudes[i]
            df_city["date"] = pd.to_datetime(df_city["date"])
            
            all_dataframes.append(df_city)
        
        return pd.concat(all_dataframes, ignore_index=True) if all_dataframes else pd.DataFrame()
    
    except Exception as e:
        st.error(f"❌ API Error: {str(e)}")
        return pd.DataFrame()

def page_collection():
    """Data collection page."""

    st.title("Weather Data Collection")
    st.markdown(
        "Fetch weather data from Open-Meteo API for multiple cities"
    )

   

    # =====================================================
    # SIDEBAR
    # =====================================================

    render_sidebar_header()
    render_page_navigation()

    st.sidebar.markdown("### ⚙️ Configuration")

    city_input = st.sidebar.text_area(
        "Enter cities (one per line)",
        placeholder="Mumbai\nDelhi\nBangalore\nChennai",
        height=100,
        help="Max 4 cities"
    )

    cities = [
        c.strip()
        for c in city_input.split("\n")
        if c.strip()
    ][:4]

    col1, col2 = st.sidebar.columns(2)

    with col1:
        start_date = st.date_input(
            "Start Date",
            value=datetime(2023, 1, 1),
            min_value=datetime(2022, 1, 1),
            max_value=datetime.now()
        )

    with col2:
        end_date = st.date_input(
            "End Date",
            value=datetime.now().date(),
            min_value=datetime(2022, 1, 1),
            max_value=datetime.now()
        )

    # =====================================================
    # FETCH BUTTON
    # =====================================================

    if st.sidebar.button(
        "🚀 Fetch Weather Data",
        use_container_width=True
    ):

        if not cities:
            st.error("❌ Please enter at least one city")

        elif start_date >= end_date:
            st.error("❌ Start date must be before end date")

        else:

            progress = st.progress(0)

            status = st.status(
                "📡 Fetching data...",
                expanded=True
            )

            with status:

                st.write(
                    f"🔄 Collecting data for: {', '.join(cities)}"
                )

                df = fetch_weather_data(
                    cities,
                    pd.Timestamp(start_date),
                    pd.Timestamp(end_date)
                )

            progress.progress(100)

            if df.empty:

                st.error(
                    "❌ No data found. Check city names or date range."
                )

            else:

                st.session_state.weather_df = df
                st.session_state.processed_df = None

                st.success(
                    f"✅ Successfully collected {len(df)} records!"
                )

    # =====================================================
    # DISPLAY DATA
    # =====================================================

    if st.session_state.weather_df is not None:

        df = st.session_state.weather_df

        # Preview
        st.subheader("📊 Data Preview")

        st.dataframe(
            df.head(10),
            use_container_width=True
        )

        # =================================================
        # SUMMARY METRICS
        # =================================================

        col1, col2, col3, col4 = st.columns(4)

        col1.metric(
            "📊 Total Records",
            len(df)
        )

        col2.metric(
            "🏙️ Cities",
            df["city"].nunique()
        )

        col3.metric(
            "📅 Date Range",
            f"{df['date'].min().date()} to "
            f"{df['date'].max().date()}"
        )

        col4.metric(
            "📈 Features",
            len(df.columns)
        )

        # =================================================
        # DOWNLOAD + ANALYSIS BUTTONS
        # =================================================

        col1, col2 = st.columns(2)

        with col1:

            csv = df.to_csv(index=False)

            st.download_button(
                "⬇️ Download CSV",
                csv,
                "weather_data.csv",
                "text/csv",
                use_container_width=True
            )

        with col2:

            if st.button(
                "→ Go to Analysis",
                use_container_width=True,
                type="primary"
            ):

                st.session_state.processed_df = (
                    preprocess_weather_data(df)
                )

                st.session_state.page = "analysis"

                st.rerun()

     #footer
    st.markdown("""
<style>
.footer {
    position: fixed;
    left: 0;
    bottom: 0;
    width: 100%;
    text-align: center;
    padding: 12px;
    background-color: #0E1117;
    color: gray;
    font-size: 14px;
    border-top: 1px solid #333;
}
</style>

<div class="footer">
    🌤️ Built with ❤️ using Streamlit • Designed & Developed by Prajakta Mishra
</div>
""", unsafe_allow_html=True)                   
# ═══════════════════════════════════════════════════════════════════════════════
#  9. PAGE 2: DATA ANALYSIS - SIDEBAR FILTERS
# ═══════════════════════════════════════════════════════════════════════════════
def render_analysis_sidebar(df: pd.DataFrame):
    """Render dynamic sidebar for analysis page."""

    render_sidebar_header()
    render_page_navigation()

    st.sidebar.markdown("### 🔍 Filters")

    cities_all = sorted(df["city"].unique().tolist())
    min_date = df["date"].min().date()
    max_date = df["date"].max().date()
    months_all = sorted(df["month"].unique())
    month_names = {
        1: "Jan", 2: "Feb", 3: "Mar", 4: "Apr", 5: "May", 6: "Jun",
        7: "Jul", 8: "Aug", 9: "Sep", 10: "Oct", 11: "Nov", 12: "Dec"
    }
    t_min = float(df["temperature_2m_mean"].min())
    t_max = float(df["temperature_2m_mean"].max())

    # Initialize session state defaults ONCE (before widgets are created)
    if "cities_filter" not in st.session_state:
        st.session_state["cities_filter"] = cities_all
    if "date_filter" not in st.session_state:
        st.session_state["date_filter"] = (min_date, max_date)
    if "months_filter" not in st.session_state:
        st.session_state["months_filter"] = months_all
    if "metric_filter" not in st.session_state:
        st.session_state["metric_filter"] = "Temperature"
    if "temp_filter" not in st.session_state:
        st.session_state["temp_filter"] = (t_min, t_max)

    # City filter
    cities_sel = st.sidebar.multiselect(
        "🏙️ Cities",
        cities_all,
        key="cities_filter",
        help="Select cities to analyze"
    )

    # Date range filter
    date_range = st.sidebar.date_input(
        "📅 Date Range",
        min_value=min_date,
        max_value=max_date,
        key="date_filter",
        help="Filter by date range"
    )

    # Month filter
    months_sel = st.sidebar.multiselect(
        "🗓️ Months",
        months_all,
        key="months_filter",
        format_func=lambda x: month_names[x],
        help="Select specific months"
    )

    # Metric selector
    metric_options = ["Temperature", "Rainfall", "Wind Speed", "UV Index", "Visibility", "Pressure"]
    metric_sel = st.sidebar.selectbox(
        "📈 Primary Metric",
        metric_options,
        key="metric_filter",
        help="Metric for detailed analysis"
    )

    # Temperature range
    temp_range = st.sidebar.slider(
        "🌡️ Temperature Range (°C)",
        t_min, t_max,
        key="temp_filter",
        help="Filter by temperature"
    )

    st.sidebar.divider()

    def reset_filters():
        st.session_state["cities_filter"] = cities_all
        st.session_state["date_filter"] = (min_date, max_date)
        st.session_state["months_filter"] = months_all
        st.session_state["metric_filter"] = "Temperature"
        st.session_state["temp_filter"] = (t_min, t_max)

    st.sidebar.button("🔄 Reset Filters", use_container_width=True, on_click=reset_filters)

    return cities_sel, date_range, months_sel, metric_sel, temp_range


def apply_filters(df: pd.DataFrame, cities_sel, date_range, months_sel, temp_range):
    """Apply all filters to dataframe."""
    filtered_df = df.copy()
    
    if cities_sel:
        filtered_df = filtered_df[filtered_df["city"].isin(cities_sel)]
    
    if len(date_range) == 2:
        filtered_df = filtered_df[
            (filtered_df["date"].dt.date >= date_range[0]) &
            (filtered_df["date"].dt.date <= date_range[1])
        ]
    
    if months_sel:
        filtered_df = filtered_df[filtered_df["month"].isin(months_sel)]
    
    filtered_df = filtered_df[
        (filtered_df["temperature_2m_mean"] >= temp_range[0]) &
        (filtered_df["temperature_2m_mean"] <= temp_range[1])
    ]
    
    return filtered_df

# ═══════════════════════════════════════════════════════════════════════════════
#  10. ANALYSIS TABS (Visualization Functions)
# ═══════════════════════════════════════════════════════════════════════════════

# [Time Series Tab]
def tab_timeseries(df: pd.DataFrame, metric_sel: str):
    """Time series analysis tab."""
    st.markdown(f'<div class="section-header">📈 Temperature Trends</div>', unsafe_allow_html=True)
    
    roll = st.slider("Rolling Average Window", 3, 60, 14)
    
    fig = go.Figure()
    for i, city in enumerate(df["city"].unique()):
        sub = df[df["city"] == city].sort_values("date")
        roll_mean = sub["temperature_2m_mean"].rolling(roll, center=True).mean()
        
        fig.add_trace(go.Scatter(
            x=sub["date"], y=sub["temperature_2m_mean"],
            mode="lines", name=f"{city} (daily)",
            line=dict(color=PALETTE[i % len(PALETTE)], width=1),
            opacity=0.3
        ))
        
        fig.add_trace(go.Scatter(
            x=sub["date"], y=roll_mean,
            mode="lines", name=f"{city} ({roll}d avg)",
            line=dict(color=PALETTE[i % len(PALETTE)], width=2.5)
        ))
    
    apply_chart_style(fig, 480, "Temperature Timeline")
    st.plotly_chart(fig, use_container_width=True)
    
    # Rainfall & Wind side-by-side
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown('<div class="section-header">🌧️ Rainfall Trend</div>', unsafe_allow_html=True)
        fig2 = go.Figure()
        for i, city in enumerate(df["city"].unique()):
            sub = df[df["city"] == city].sort_values("date")
            fig2.add_trace(go.Bar(
                x=sub["date"], y=sub["rain_sum"],
                name=city, marker_color=PALETTE[i % len(PALETTE)],
                opacity=0.8
            ))
        fig2.update_layout(barmode="overlay")
        apply_chart_style(fig2, 380, "Daily Rainfall")
        st.plotly_chart(fig2, use_container_width=True)
    
    with col2:
        st.markdown('<div class="section-header">💨 Wind Speed Trend</div>', unsafe_allow_html=True)
        fig3 = go.Figure()
        for i, city in enumerate(df["city"].unique()):
            sub = df[df["city"] == city].sort_values("date")
            fig3.add_trace(go.Scatter(
                x=sub["date"], y=sub["wind_speed_10m_max"],
                mode="lines", name=city,
                line=dict(color=PALETTE[i % len(PALETTE)], width=2),
                fill="tozeroy"
            ))
        apply_chart_style(fig3, 380, "Wind Speed")
        st.plotly_chart(fig3, use_container_width=True)

# [Comparative Tab]
def tab_comparative(df: pd.DataFrame):
    """Comparative analysis tab."""
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown('<div class="section-header">🏙️ City Temperature Comparison</div>', unsafe_allow_html=True)
        agg = df.groupby("city").agg(
            avg=("temperature_2m_mean", "mean"),
            min=("temperature_2m_min", "min"),
            max=("temperature_2m_max", "max")
        ).reset_index().sort_values("avg", ascending=False)
        
        fig = go.Figure()
        fig.add_trace(go.Bar(name="Min", x=agg["city"], y=agg["min"], marker_color="#60a5fa"))
        fig.add_trace(go.Bar(name="Avg", x=agg["city"], y=agg["avg"], marker_color="#22d3ee"))
        fig.add_trace(go.Bar(name="Max", x=agg["city"], y=agg["max"], marker_color="#fb7185"))
        fig.update_layout(barmode="group")
        apply_chart_style(fig, 380, "Temperature by City")
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        st.markdown('<div class="section-header">🌧️ Rainfall Distribution</div>', unsafe_allow_html=True)
        fig2 = px.box(df, x="city", y="rain_sum", color="city",
                      color_discrete_sequence=PALETTE, points="outliers")
        apply_chart_style(fig2, 380)
        st.plotly_chart(fig2, use_container_width=True)
    
    # Heatmap
    st.markdown('<div class="section-header">📅 Monthly Temperature Heatmap</div>', unsafe_allow_html=True)
    pivot = df.groupby(["city", "month_name"])["temperature_2m_mean"].mean().unstack()
    month_order = ["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"]
    pivot = pivot.reindex(columns=[m for m in month_order if m in pivot.columns])
    
    fig3 = px.imshow(pivot, color_continuous_scale="RdYlBu_r", aspect="auto")
    apply_chart_style(fig3, 300)
    st.plotly_chart(fig3, use_container_width=True)

# [Correlation Tab]
def tab_correlation(df: pd.DataFrame):
    """Correlation analysis tab."""
    st.markdown('<div class="section-header">🔗 Feature Correlations</div>', unsafe_allow_html=True)
    
    num_cols = [c for c in df.columns if df[c].dtype in [np.float64, np.int64]]
    num_cols = [c for c in num_cols if c not in ["latitude", "longitude", "weekday_num"]]
    
    if len(num_cols) > 2:
        corr = df[num_cols].corr()
        fig = px.imshow(corr, color_continuous_scale="RdYlGn", zmin=-1, zmax=1)
        apply_chart_style(fig, 500)
        st.plotly_chart(fig, use_container_width=True)
    
    # Bubble chart
    col1, col2 = st.columns(2)
    with col1:
        st.markdown('<div class="section-header">🫧 Temp vs Rain</div>', unsafe_allow_html=True)
        fig2 = px.scatter(df, x="temperature_2m_mean", y="rain_sum",
                          color="city", size="wind_speed_10m_max",
                          color_discrete_sequence=PALETTE, opacity=0.7)
        apply_chart_style(fig2, 380)
        st.plotly_chart(fig2, use_container_width=True)
    
    with col2:
        st.markdown('<div class="section-header">🌡️ Pressure vs Temp</div>', unsafe_allow_html=True)
        fig3 = px.scatter(df, x="pressure_msl_mean", y="temperature_2m_mean",
                          color="season", color_discrete_sequence=PALETTE,
                          trendline="lowess", opacity=0.7)
        apply_chart_style(fig3, 380)
        st.plotly_chart(fig3, use_container_width=True)

# [Distribution Tab]
def tab_distributions(df: pd.DataFrame):
    metric_options = {
        "Mean Temperature":  "temperature_2m_mean",
        "Daily Rainfall":    "rain_sum",
        "Max Wind Speed":    "wind_speed_10m_max",
        "UV Index":          "uv_index_max",
        "Visibility":        "visibility_mean",
        "Pressure":          "pressure_msl_mean",
        "Temp Range":        "temp_range",
    }
    sel = st.selectbox("Choose metric for distribution analysis", list(metric_options.keys()))
    col = metric_options[sel]

    c1, c2 = st.columns(2)
    with c1:
        st.markdown('<div class="section-header">📊 Histogram + KDE</div>', unsafe_allow_html=True)
        fig = px.histogram(df, x=col, color="city", nbins=50,
                           color_discrete_sequence=PALETTE,
                           marginal="violin", opacity=0.75, barmode="overlay")
        apply_chart_style(fig, 380, f"{sel} — Histogram & KDE")
        st.plotly_chart(fig, use_container_width=True)

    with c2:
        st.markdown('<div class="section-header">🎻 Violin Plot</div>', unsafe_allow_html=True)
        fig2 = px.violin(df, x="city", y=col, color="city",
                         color_discrete_sequence=PALETTE,
                         box=True, points="outliers")
        apply_chart_style(fig2, 380, f"{sel} — Violin Plot by City")
        st.plotly_chart(fig2, use_container_width=True)

    c3, c4 = st.columns(2)
    with c3:
        st.markdown('<div class="section-header">📦 Box Plot by Season</div>', unsafe_allow_html=True)
        fig3 = px.box(df, x="season", y=col, color="season",
                      color_discrete_sequence=PALETTE,
                      category_orders={"season":["Winter","Spring","Summer","Autumn"]})
        apply_chart_style(fig3, 360, f"{sel} — Box Plot by Season")
        st.plotly_chart(fig3, use_container_width=True)

    with c4:
        st.markdown('<div class="section-header">📅 Monthly Distribution</div>', unsafe_allow_html=True)
        fig4 = px.box(df, x="month_name", y=col, color="city",
                      color_discrete_sequence=PALETTE,
                      category_orders={"month_name":
                          ["Jan","Feb","Mar","Apr","May","Jun",
                           "Jul","Aug","Sep","Oct","Nov","Dec"]})
        apply_chart_style(fig4, 360, f"{sel} — Monthly Distribution")
        st.plotly_chart(fig4, use_container_width=True)


# [Environmental Tab]

def tab_environmental(df: pd.DataFrame):
    c1, c2 = st.columns(2)
    with c1:
        st.markdown('<div class="section-header">☀ UV Index Analysis</div>', unsafe_allow_html=True)
        uv_monthly = df.groupby(["month_name","city"])["uv_index_max"].mean().reset_index()
        fig = px.line(uv_monthly, x="month_name", y="uv_index_max", color="city",
                      markers=True, color_discrete_sequence=PALETTE,
                      category_orders={"month_name":
                          ["Jan","Feb","Mar","Apr","May","Jun",
                           "Jul","Aug","Sep","Oct","Nov","Dec"]})
        apply_chart_style(fig, 360, "Monthly Avg UV Index by City")
        st.plotly_chart(fig, use_container_width=True)

    with c2:
        st.markdown('<div class="section-header">👁💧 Visibility vs Precipitation</div>', unsafe_allow_html=True)
        fig2 = px.scatter(df, x="precipitation_hours", y="visibility_mean",
                          color="city", color_discrete_sequence=PALETTE,
                          trendline="lowess", opacity=0.65,
                          hover_data=["date","rain_sum"])
        apply_chart_style(fig2, 360, "Visibility vs Precipitation Hours")
        st.plotly_chart(fig2, use_container_width=True)

    c3, c4 = st.columns(2)
    with c3:
        st.markdown('<div class="section-header">🌤 Daylight Duration Analysis</div>', unsafe_allow_html=True)
        dl = df.groupby(["month_name","city"])["daylight_hours"].mean().reset_index()
        fig3 = px.bar(dl, x="month_name", y="daylight_hours", color="city",
                      barmode="group", color_discrete_sequence=PALETTE,
                      category_orders={"month_name":
                          ["Jan","Feb","Mar","Apr","May","Jun",
                           "Jul","Aug","Sep","Oct","Nov","Dec"]})
        apply_chart_style(fig3, 360, "Avg Daylight Hours by Month")
        st.plotly_chart(fig3, use_container_width=True)

    with c4:
        st.markdown('<div class="section-header">💨 Wind Gust vs Max Wind</div>', unsafe_allow_html=True)
        fig4 = px.scatter(df, x="wind_speed_10m_max", y="wind_gusts_10m_max",
                          color="city", color_discrete_sequence=PALETTE,
                          opacity=0.65, trendline="ols",
                          hover_data=["date","city"])
        fig4.add_shape(type="line",
                       x0=df["wind_speed_10m_max"].min(), y0=df["wind_speed_10m_max"].min(),
                       x1=df["wind_speed_10m_max"].max(), y1=df["wind_speed_10m_max"].max(),
                       line=dict(color="#94a3b8", dash="dash"))
        apply_chart_style(fig4, 360, "Wind Speed vs Gusts (dashed=1:1)")
        st.plotly_chart(fig4, use_container_width=True)

    # Wind rose per city
    st.markdown('<div class="section-header">🧭 Wind Category Distribution</div>', unsafe_allow_html=True)
    wc = (df.groupby(["city","wind_category"])
            .size().reset_index(name="count"))
    fig5 = px.bar(wc, x="city", y="count", color="wind_category",
                  barmode="stack", color_discrete_sequence=PALETTE)
    apply_chart_style(fig5, 360, "Wind Severity Categories by City")
    st.plotly_chart(fig5, use_container_width=True)

# [Advanced Tab]

def tab_advanced(df: pd.DataFrame):
    # ── Anomaly Detection ──────────────────────────────────────
# ── Anomaly Detection ──────────────────────────────────────
    st.markdown('<div class="section-header">🚨 Weather Anomaly Detection</div>', unsafe_allow_html=True)

    feat_cols = ["temperature_2m_mean","rain_sum","wind_speed_10m_max","pressure_msl_mean"]
    feat_cols = [c for c in feat_cols if c in df.columns]

    if len(df) < 10:
        st.warning("⚠️ At least 10 records are required for anomaly detection.")
    else:
       X = df[feat_cols].fillna(df[feat_cols].median())

       iso = IsolationForest(contamination=0.04, random_state=42)

       df2 = df.copy()
       df2["anomaly"] = iso.fit_predict(X)
       df2["anomaly_label"] = df2["anomaly"].map({1: "Normal", -1: "Anomaly"})

       fig = px.scatter(
        df2,
        x="date",
        y="temperature_2m_mean",
        color="anomaly_label",
        color_discrete_map={"Normal":"#22d3ee","Anomaly":"#fb7185"},
        size="rain_sum",
        size_max=18,
        hover_data=["city","wind_speed_10m_max","pressure_msl_mean"],
        opacity=0.75
    )

       apply_chart_style(fig, 400, "Anomaly Detection — Temperature Timeline")
       st.plotly_chart(fig, use_container_width=True)

       n_anom = (df2["anomaly"] == -1).sum()

       st.markdown(
        f"""
        <div class="insight-box">
        🔍 Isolation Forest detected <strong class="insight-highlight">{n_anom} anomalous days</strong>
        ({n_anom/len(df2)*100:.1f}% of records).
        </div>
        """,
        unsafe_allow_html=True,)

    # ── KMeans Clustering ─────────────────────────────────────
    
    st.markdown('<div class="section-header">🔵 Weather Pattern Clustering</div>', unsafe_allow_html=True)

    X = df[feat_cols].fillna(df[feat_cols].median())

    n_samples = len(X)

    if n_samples < 3:
        st.warning("⚠️ At least 3 records are required for clustering.")
    else:
        max_clusters = min(8, n_samples)

        k = st.slider(
        "Number of clusters (k)",
        min_value=2,
        max_value=max_clusters,
        value=min(4, max_clusters),
        key="kmeans_k"
    )

        scaler = StandardScaler()
        X_s = scaler.fit_transform(X)

        km = KMeans(
        n_clusters=k,
        random_state=42,
        n_init=10
    )

        df2 = df.copy()
        df2["cluster_num"] = km.fit_predict(X_s)
        df2["cluster"] = df2["cluster_num"].astype(str)

        fig2 = px.scatter(
        df2,
        x="temperature_2m_mean",
        y="rain_sum",
        color="cluster",
        symbol="city",
        color_discrete_sequence=PALETTE,
        hover_data=["date","city","wind_speed_10m_max"],
        opacity=0.75
    )

        apply_chart_style(fig2, 420, f"KMeans Clustering (k={k}) — Temp vs Rain")
        st.plotly_chart(fig2, use_container_width=True)

        fig3 = px.parallel_coordinates(
        df2,
        dimensions=feat_cols,
        color="cluster_num",
        color_continuous_scale=px.colors.sequential.Plasma,
    )

        apply_chart_style(fig3, 380, "Parallel Coordinates — Cluster Profiles")
        st.plotly_chart(fig3, use_container_width=True)

    # ── Rolling Forecast (linear trend extension) ─────────────
    st.markdown('<div class="section-header">🔮 Simple Trend Forecast</div>', unsafe_allow_html=True)
    city_sel = st.selectbox("Select city for forecast", df["city"].unique(), key="fc_city")
    horizon = st.slider("Forecast horizon (days)", 7, 90, 30, key="fc_horizon")
    
    sub = df[df["city"] == city_sel].sort_values("date")[["date","temperature_2m_mean"]].dropna()
    if len(sub) < 2:
        st.warning("⚠️ Not enough data for forecasting.")
        return 
    
    sub["t"] = (sub["date"] - sub["date"].min()).dt.days
    slope, intercept, r, p, se = stats.linregress(sub["t"], sub["temperature_2m_mean"])
    future_t = np.arange(sub["t"].max() + 1, sub["t"].max() + horizon + 1)
    future_dates = [sub["date"].max() + pd.Timedelta(days=int(x - sub["t"].max()))
                    for x in future_t]
    forecast = slope * future_t + intercept

    fig4 = go.Figure()
    roll14 = sub["temperature_2m_mean"].rolling(14, center=True).mean()
    fig4.add_trace(go.Scatter(x=sub["date"], y=sub["temperature_2m_mean"],
                              mode="lines", name="Actual", opacity=0.4,
                              line=dict(color="#22d3ee", width=1)))
    fig4.add_trace(go.Scatter(x=sub["date"], y=roll14,
                              mode="lines", name="14-day avg",
                              line=dict(color="#22d3ee", width=2.5)))
    fig4.add_trace(go.Scatter(x=future_dates, y=forecast,
                              mode="lines", name="Linear Forecast",
                              line=dict(color="#fbbf24", width=2.5, dash="dash")))
    fig4.add_vrect(x0=sub["date"].max(), x1=future_dates[-1],
                   fillcolor="rgba(251,191,36,0.05)", layer="below", line_width=0,
                   annotation_text="Forecast", annotation_position="top left",
                   annotation_font_color="#fbbf24")
    apply_chart_style(fig4, 400, f"Temperature Forecast — {city_sel} (+{horizon} days)")
    st.plotly_chart(fig4, use_container_width=True)
    st.markdown(f"""<div class="insight-box">
        📐 Linear regression (R²={r**2:.3f}) trend: slope = <strong>{slope:+.3f}°C/day</strong>.
        Forecast reaches <strong class="insight-highlight">{forecast[-1]:.1f}°C</strong>
        in {horizon} days.
    </div>""", unsafe_allow_html=True)

# [Insights Tab]
def tab_insights(df: pd.DataFrame):
    """Auto-generated insights tab."""
    st.markdown('<div class="section-header">🤖 Key Insights</div>', unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        hottest = df.groupby("city")["temperature_2m_mean"].mean().idxmax()
        temp = df[df["city"] == hottest]["temperature_2m_mean"].mean()
        st.markdown(f"""<div class="insight-box">
            🌡️ <strong>Hottest City</strong><br>
            <strong class="insight-highlight">{hottest}</strong> averages {temp:.1f}°C
        </div>""", unsafe_allow_html=True)
    
    with col2:
        coldest = df.groupby("city")["temperature_2m_mean"].mean().idxmin()
        temp = df[df["city"] == coldest]["temperature_2m_mean"].mean()
        st.markdown(f"""<div class="insight-box">
            ❄️ <strong>Coldest City</strong><br>
            <strong class="insight-highlight">{coldest}</strong> averages {temp:.1f}°C
        </div>""", unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    with col1:
        rainiest_m = df.groupby("month_name")["rain_sum"].sum().idxmax()
        rain = df[df["month_name"] == rainiest_m]["rain_sum"].sum()
        st.markdown(f"""<div class="insight-box">
            🌧️ <strong>Rainiest Month</strong><br>
            <strong class="insight-highlight">{rainiest_m}</strong>: {rain:.1f} mm total
        </div>""", unsafe_allow_html=True)
    
    with col2:
        windiest = df.groupby("city")["wind_speed_10m_max"].mean().idxmax()
        wind = df[df["city"] == windiest]["wind_speed_10m_max"].mean()
        st.markdown(f"""<div class="insight-box">
            💨 <strong>Windiest City</strong><br>
            <strong class="insight-highlight">{windiest}</strong>: {wind:.1f} km/h avg
        </div>""", unsafe_allow_html=True)
    
    # Statistical summary
    st.markdown('<div class="section-header">📋 Summary Statistics</div>', unsafe_allow_html=True)
    stat_cols = [c for c in ["temperature_2m_mean", "rain_sum", "wind_speed_10m_max",
                             "uv_index_max", "visibility_mean", "pressure_msl_mean"]
                 if c in df.columns]
    summary = df[stat_cols].describe().T.round(2)
    st.dataframe(summary, use_container_width=True)


def page_analysis():
    """Data analysis page."""

    st.title("📊 Weather Analytics")

    # =====================================================
    # BACK BUTTON
    # =====================================================

    if st.sidebar.button("⬅ Back to Collection"):

        st.session_state.page = "collection"

        st.rerun()

    # =====================================================
    # LOAD DATA
    # =====================================================

    if st.session_state.processed_df is not None:

        df = st.session_state.processed_df

    elif st.session_state.weather_df is not None:

        df = preprocess_weather_data(
            st.session_state.weather_df
        )

        st.session_state.processed_df = df

    else:

        st.markdown("""
        <div class="empty-state">
            <div class="empty-state-icon">📁</div>
            <div class="empty-state-title">
                No Data Available
            </div>
            <div class="empty-state-desc">
                Please collect weather data first.
            </div>
        </div>
        """, unsafe_allow_html=True)

        return

    # =====================================================
    # SIDEBAR
    # =====================================================


    cities_sel, date_range, months_sel, metric_sel, temp_range = render_analysis_sidebar(df)

    # =====================================================
    # FILTER DATA
    # =====================================================

    filtered_df = df.copy()

    if cities_sel:

        filtered_df = filtered_df[
            filtered_df["city"].isin(cities_sel)
        ]

    if len(date_range) == 2:

        filtered_df = filtered_df[

            (filtered_df["date"].dt.date >= date_range[0])

            &

            (filtered_df["date"].dt.date <= date_range[1])

        ]

    if months_sel:

        filtered_df = filtered_df[
            filtered_df["month"].isin(months_sel)
        ]

    filtered_df = filtered_df[

        (filtered_df["temperature_2m_mean"] >= temp_range[0])

        &

        (filtered_df["temperature_2m_mean"] <= temp_range[1])

    ]

    # =====================================================
    # EMPTY CHECK
    # =====================================================

    if filtered_df.empty:

        st.warning(
            "No data matches selected filters."
        )

        return

    # =====================================================
    # KPI CARDS
    # =====================================================

    render_kpi_cards(filtered_df)

    # =====================================================
    # TABS
    # =====================================================

    tabs = st.tabs([

        "🏙 Comparative",
        "📈 Time Series",        
        "🔗 Correlation",
        "📊 Distribution",
        "🌿 Environment",
        "🔬 Advanced",
        "💡 Insights"

    ])

    with tabs[0]:

        tab_timeseries(
            filtered_df,
            metric_sel
        )

    with tabs[1]:

        tab_comparative(filtered_df)

    with tabs[2]:

        tab_correlation(filtered_df)

    with tabs[3]:

        tab_distributions(filtered_df)

    with tabs[4]:

        tab_environmental(filtered_df)

    with tabs[5]:

        tab_advanced(filtered_df)

    with tabs[6]:

        tab_insights(filtered_df)
    
    #footer
    st.markdown("""
<style>
.footer {
    position: fixed;
    left: 0;
    bottom: 0;
    width: 100%;
    text-align: center;
    padding: 12px;
    background-color: #0E1117;
    color: gray;
    font-size: 14px;
    border-top: 1px solid #333;
}
</style>

<div class="footer">
     Built with ❤️ using Streamlit • Designed & Developed by Prajakta Mishra
</div>
""", unsafe_allow_html=True)
# ═══════════════════════════════════════════════════════════════════════════════
#  11. MAIN APP ROUTER
# ═══════════════════════════════════════════════════════════════════════════════

if __name__ == "__main__":
    if st.session_state.page == "collection":
        page_collection()
    elif st.session_state.page == "analysis":
        page_analysis()
    else:
        page_collection()
