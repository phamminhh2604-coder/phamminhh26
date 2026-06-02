import streamlit as st
import pandas as pd
import plotly.graph_objects as go

# ═══════════════════════════════════════════════════════════════════════════════
# PAGE CONFIGURATION
# ═══════════════════════════════════════════════════════════════════════════════
st.set_page_config(
    page_title="Stock Price Analysis — Academic Pipeline",
    page_icon="📈",
    layout="wide",
)

# ═══════════════════════════════════════════════════════════════════════════════
# GLOBAL CSS
# ═══════════════════════════════════════════════════════════════════════════════
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Space+Mono:wght@400;700&family=DM+Sans:wght@300;400;600&display=swap');

/* ── Global ─────────────────────────────────────────────────────────────────── */
html, body, [class*="css"] { font-family: 'DM Sans', sans-serif; }
.stApp { background: #0b0f1a; color: #e8eaf0; }

/* ── Hero ───────────────────────────────────────────────────────────────────── */
.hero-title {
    font-family: 'Space Mono', monospace;
    font-size: 2.5rem; font-weight: 700; letter-spacing: -0.5px;
    background: linear-gradient(135deg, #00e5ff 0%, #7c4dff 60%, #ff4081 100%);
    -webkit-background-clip: text; -webkit-text-fill-color: transparent;
    background-clip: text; margin-bottom: 0.15rem;
}
.hero-subtitle {
    font-size: 0.90rem; font-weight: 300; color: #8892a4;
    letter-spacing: 0.12em; text-transform: uppercase; margin-bottom: 0.5rem;
}

/* ── Wizard Step Progress Bar ───────────────────────────────────────────────── */
.stepper-wrap {
    display: flex; align-items: flex-start; justify-content: center;
    padding: 1.8rem 0 0.6rem 0;
}
.step-item {
    display: flex; flex-direction: column; align-items: center;
    gap: 0.5rem; min-width: 76px; max-width: 100px;
}
.step-circle {
    width: 42px; height: 42px; border-radius: 50%; border: 2px solid;
    display: flex; align-items: center; justify-content: center;
    font-family: 'Space Mono', monospace; font-size: 0.86rem; font-weight: 700;
    transition: all 0.25s ease; flex-shrink: 0;
}
.step-circle.active {
    background: linear-gradient(135deg, #7c4dff, #00e5ff);
    border-color: transparent; color: #0b0f1a;
    box-shadow: 0 0 20px rgba(124,77,255,0.5), 0 0 40px rgba(0,229,255,0.15);
}
.step-circle.completed { background: #131929; border-color: #00e5ff; color: #00e5ff; }
.step-circle.upcoming  { background: transparent; border-color: #1e2a40; color: #3a4560; }
.step-label {
    font-family: 'Space Mono', monospace; font-size: 0.54rem;
    letter-spacing: 0.10em; text-transform: uppercase; text-align: center; line-height: 1.6;
}
.step-label.active   { color: #e8eaf0; }
.step-label.completed { color: #00e5ff; }
.step-label.upcoming  { color: #3a4560; }
.step-line { flex: 1; height: 2px; margin-top: 22px; min-width: 16px; max-width: 52px; }
.step-line.done    { background: linear-gradient(90deg, #00e5ff55, #00e5ff11); }
.step-line.pending { background: #1e2a40; }

/* ── Dividers ───────────────────────────────────────────────────────────────── */
.rule     { height:1px; background:linear-gradient(90deg,#00e5ff33,#7c4dff55,transparent); margin:1.4rem 0 1.8rem 0; border:none; }
.nav-rule { height:1px; background:#1e2a40; margin:2.2rem 0 1.1rem 0; border:none; }

/* ── Step header ────────────────────────────────────────────────────────────── */
.step-badge {
    display: inline-flex; align-items: center; gap: 0.45rem;
    font-family: 'Space Mono', monospace; font-size: 0.70rem;
    letter-spacing: 0.20em; text-transform: uppercase; color: #8892a4;
    background: #131929; border: 1px solid #1e2a40; border-radius: 20px;
    padding: 0.28rem 0.85rem; margin-bottom: 0.65rem;
}
.step-h1  { font-family:'Space Mono',monospace; font-size:1.32rem; font-weight:700; color:#e8eaf0; margin-bottom:.2rem; }
.step-p   { font-size:.87rem; color:#8892a4; line-height:1.78; margin-bottom:1.4rem; }

/* ── Section label ──────────────────────────────────────────────────────────── */
.section-label {
    font-family:'Space Mono',monospace; font-size:.70rem; letter-spacing:.18em;
    text-transform:uppercase; color:#00e5ff; margin-bottom:.55rem;
}

/* ── Metrics ────────────────────────────────────────────────────────────────── */
[data-testid="metric-container"] { background:#131929; border:1px solid #1e2a40; border-radius:12px; padding:1rem 1.2rem; }
[data-testid="stMetricDelta"]    { font-size:.82rem !important; }

/* ── DataFrame ──────────────────────────────────────────────────────────────── */
[data-testid="stDataFrame"] { border-radius:10px; overflow:hidden; }

/* ── Alerts ─────────────────────────────────────────────────────────────────── */
[data-testid="stAlert"] { border-radius:8px; font-size:.88rem; }

/* ── File uploader ──────────────────────────────────────────────────────────── */
[data-testid="stFileUploader"] {
    background:#131929; border:1.5px dashed #7c4dff66;
    border-radius:12px; padding:1rem 1.5rem; transition:border-color .3s;
}
[data-testid="stFileUploader"]:hover { border-color:#00e5ff99; }

/* ── Buttons (nav + action) ─────────────────────────────────────────────────── */
div[data-testid="stButton"] > button {
    background: linear-gradient(135deg, #7c4dff, #00e5ff);
    color: #0b0f1a; font-family: 'Space Mono', monospace;
    font-size: .78rem; font-weight: 700; letter-spacing: .09em;
    border: none; border-radius: 8px; padding: .52rem 1.1rem;
    transition: opacity .2s; width: 100%;
}
div[data-testid="stButton"] > button:hover  { opacity: .83; }
div[data-testid="stButton"] > button:disabled {
    background: #1e2a40 !important; color: #3a4560 !important; opacity: .55 !important;
}

/* ── SMA control box ────────────────────────────────────────────────────────── */
.sma-box {
    background:#131929; border:1px solid #1e2a40; border-radius:12px;
    padding:1rem 1.4rem .5rem 1.4rem; margin-bottom:1.2rem;
}
.sma-box-label {
    font-family:'Space Mono',monospace; font-size:.68rem;
    letter-spacing:.18em; text-transform:uppercase; color:#ffd54f; margin-bottom:.35rem;
}

/* ── Preprocessing log ──────────────────────────────────────────────────────── */
.prep-log {
    background:#0d1220; border:1px solid #1e2a40; border-left:3px solid #00e5ff;
    border-radius:10px; padding:1rem 1.4rem;
    font-family:'Space Mono',monospace; font-size:.78rem; color:#c9d1e0; line-height:2.15;
}
.log-ok   { color:#69f0ae; }
.log-info { color:#00e5ff; }
.log-warn { color:#ffd54f; }

/* ── Insights card ──────────────────────────────────────────────────────────── */
.ins-card {
    background:linear-gradient(145deg,#111827,#0d1526);
    border:1px solid #1e2a40; border-top:2px solid #7c4dff;
    border-radius:14px; padding:1.6rem 1.8rem 1.4rem; margin-top:.5rem;
}
.ins-eye  { font-family:'Space Mono',monospace; font-size:.66rem; letter-spacing:.20em; text-transform:uppercase; color:#7c4dff; margin-bottom:.3rem; }
.ins-h    { font-family:'Space Mono',monospace; font-size:1.1rem; font-weight:700; color:#e8eaf0; margin-bottom:1.2rem; }
.ins-rule { height:1px; background:linear-gradient(90deg,#7c4dff44,transparent); border:none; margin:1.2rem 0; }
.rec-lbl  { font-family:'Space Mono',monospace; font-size:.66rem; letter-spacing:.18em; text-transform:uppercase; color:#8892a4; margin-bottom:.5rem; }

/* ── Forecast card ──────────────────────────────────────────────────────────── */
.fcast-card {
    background:linear-gradient(145deg,#0f1a2e,#0d1526);
    border:1px solid #1e2a40; border-top:2px solid #00e5ff;
    border-radius:14px; padding:1.6rem 1.8rem 1.4rem; margin-top:.85rem;
}
.fcast-eye { font-family:'Space Mono',monospace; font-size:.66rem; letter-spacing:.20em; text-transform:uppercase; color:#00e5ff; margin-bottom:.3rem; }
.fcast-h   { font-family:'Space Mono',monospace; font-size:1.05rem; font-weight:700; color:#e8eaf0; margin-bottom:1.1rem; }

/* ── Code showcase expander ─────────────────────────────────────────────────── */
[data-testid="stExpander"] {
    background:#0d1220 !important; border:1px solid #1e2a40 !important;
    border-left:3px solid #7c4dff !important; border-radius:10px !important;
}
</style>
""", unsafe_allow_html=True)

# ═══════════════════════════════════════════════════════════════════════════════
# PLOTLY DARK THEME CONSTANTS
# ═══════════════════════════════════════════════════════════════════════════════
PLOTLY_DARK = dict(
    plot_bgcolor  = "rgba(0,0,0,0)",
    paper_bgcolor = "rgba(13,17,28,0.85)",
    font          = dict(family="DM Sans, sans-serif", color="#c9d1e0", size=12),
    xaxis = dict(
        gridcolor="#1e2a40", linecolor="#1e2a40", tickfont=dict(color="#8892a4"),
        rangeslider=dict(visible=False),
        showspikes=True, spikecolor="#00e5ff", spikethickness=1, spikedash="dot",
    ),
    yaxis = dict(
        gridcolor="#1e2a40", linecolor="#1e2a40", tickfont=dict(color="#8892a4"),
        showspikes=True, spikecolor="#00e5ff", spikethickness=1,
    ),
    legend     = dict(bgcolor="rgba(0,0,0,0)", bordercolor="#1e2a40", borderwidth=1),
    hoverlabel = dict(bgcolor="#131929", bordercolor="#7c4dff",
                      font=dict(family="Space Mono, monospace", color="#e8eaf0", size=11)),
    margin     = dict(l=10, r=10, t=50, b=10),
    dragmode   = "pan",
)

PLOTLY_CFG = dict(
    scrollZoom=True, displayModeBar=True,
    modeBarButtonsToRemove=["select2d", "lasso2d", "autoScale2d"],
    displaylogo=False,
)

# ═══════════════════════════════════════════════════════════════════════════════
# HELPER FUNCTIONS
# ═══════════════════════════════════════════════════════════════════════════════
def parse_volume(series: pd.Series) -> pd.Series:
    """Convert shorthand strings like '73.63M' or '1.2B' to plain floats."""
    if pd.api.types.is_numeric_dtype(series):
        return series
    multipliers = {"K": 1_000, "M": 1_000_000, "B": 1_000_000_000}
    def _convert(val):
        if pd.isna(val):
            return float("nan")
        s = str(val).strip().upper().replace(",", "")
        if s and s[-1] in multipliers:
            try:
                return float(s[:-1]) * multipliers[s[-1]]
            except ValueError:
                return float("nan")
        try:
            return float(s)
        except ValueError:
            return float("nan")
    return series.apply(_convert)


def build_candlestick(df, date_col, open_col, high_col, low_col, close_col, title_suffix=""):
    """Return a styled Plotly candlestick Figure."""
    fig = go.Figure(go.Candlestick(
        x=df[date_col], open=df[open_col], high=df[high_col],
        low=df[low_col], close=df[close_col], name="OHLC",
        increasing=dict(line=dict(color="#00e5ff", width=1), fillcolor="rgba(0,229,255,0.15)"),
        decreasing=dict(line=dict(color="#ff4081", width=1), fillcolor="rgba(255,64,129,0.15)"),
        whiskerwidth=0.4,
        hovertext=[
            f"<b>Date:</b>  {d.strftime('%Y-%m-%d')}<br>"
            f"<b>Open:</b>  {o:,.2f}<br><b>High:</b>  {h:,.2f}<br>"
            f"<b>Low:</b>   {l:,.2f}<br><b>Close:</b> {c:,.2f}"
            for d, o, h, l, c in zip(
                df[date_col], df[open_col], df[high_col], df[low_col], df[close_col]
            )
        ],
        hoverinfo="text",
    ))
    fig.update_layout(
        **PLOTLY_DARK,
        title=dict(
            text=f"📊  Price Movement (Candlestick){title_suffix}",
            font=dict(family="Space Mono, monospace", size=14, color="#e8eaf0"), x=0.01,
        ),
        xaxis_title="Date", yaxis_title="Price", height=480, showlegend=True,
    )
    return fig


def build_volume_chart(df, date_col, open_col, close_col, vol_col):
    """Return a colour-coded Plotly volume bar chart."""
    price_up   = df[close_col] >= df[open_col]
    bar_colors = ["rgba(0,229,255,0.33)" if u else "rgba(255,64,129,0.33)" for u in price_up]
    bar_lines  = ["#00e5ff" if u else "#ff4081" for u in price_up]
    fig = go.Figure(go.Bar(
        x=df[date_col], y=df[vol_col], name="Volume",
        marker=dict(color=bar_colors, line=dict(color=bar_lines, width=0.6)),
        hovertemplate="<b>Date:</b>   %{x|%Y-%m-%d}<br><b>Volume:</b> %{y:,.0f}<extra></extra>",
    ))
    fig.update_layout(
        **PLOTLY_DARK,
        title=dict(
            text="📦  Trading Volume",
            font=dict(family="Space Mono, monospace", size=14, color="#e8eaf0"), x=0.01,
        ),
        xaxis_title="Date", yaxis_title="Volume", height=300, bargap=0.15,
    )
    return fig

# ═══════════════════════════════════════════════════════════════════════════════
# CODE SHOWCASE SNIPPETS
# ═══════════════════════════════════════════════════════════════════════════════
CODE_STEP1 = """\
import streamlit as st
import pandas as pd

# ── File Upload Widget ────────────────────────────────────────────────────────
uploaded_file = st.file_uploader("Drop your CSV file here", type=["csv"])

# ── Parse CSV into DataFrame ──────────────────────────────────────────────────
if uploaded_file is not None:
    df = pd.read_csv(uploaded_file, encoding="utf-8-sig")

    # Structural overview
    rows, cols        = df.shape
    numeric_cols      = len(df.select_dtypes(include="number").columns)
    missing_total     = df.isnull().sum().sum()

    # Column-level type inspection
    col_info = pd.DataFrame({
        "Column"        : df.columns,
        "Data Type"     : df.dtypes.values,
        "Non-Null Count": df.notnull().sum().values,
        "Null Count"    : df.isnull().sum().values,
    })

    # First-look preview
    st.dataframe(df.head(5))
"""

CODE_STEP2 = """\
import pandas as pd

# ── 1. Normalise column headers ───────────────────────────────────────────────
df.columns = df.columns.str.strip()
col_map    = {c.lower(): c for c in df.columns}   # case-insensitive lookup

# ── 2. Accept 'Price' as an alias for 'Close' ─────────────────────────────────
if "price" in col_map and "close" not in col_map:
    df.rename(columns={col_map["price"]: "Close"}, inplace=True)
    col_map = {c.lower(): c for c in df.columns}

# ── 3. Parse shorthand volume strings (e.g. '73.63M' → 73_630_000.0) ─────────
def parse_volume(series: pd.Series) -> pd.Series:
    multipliers = {"K": 1_000, "M": 1_000_000, "B": 1_000_000_000}
    def _convert(val):
        if pd.isna(val):
            return float("nan")
        s = str(val).strip().upper().replace(",", "")
        if s[-1] in multipliers:
            return float(s[:-1]) * multipliers[s[-1]]
        return float(s)
    return series.apply(_convert)

if "volume" in col_map:
    df[col_map["volume"]] = parse_volume(df[col_map["volume"]])

# ── 4. Cast Date → datetime64 and sort chronologically ────────────────────────
df["Date"] = pd.to_datetime(df["Date"], errors="coerce")
df = df.dropna(subset=["Date"]).sort_values("Date").reset_index(drop=True)
"""

CODE_STEP3 = """\
import plotly.graph_objects as go

# ── Candlestick Chart (OHLC) ──────────────────────────────────────────────────
fig_candle = go.Figure(go.Candlestick(
    x=df["Date"], open=df["Open"], high=df["High"],
    low=df["Low"], close=df["Close"], name="OHLC",
    increasing=dict(
        line=dict(color="#00e5ff", width=1),
        fillcolor="rgba(0, 229, 255, 0.15)",
    ),
    decreasing=dict(
        line=dict(color="#ff4081", width=1),
        fillcolor="rgba(255, 64, 129, 0.15)",
    ),
))
fig_candle.update_layout(
    title="Price Movement (Candlestick)",
    xaxis_title="Date", yaxis_title="Price", height=480,
)
st.plotly_chart(fig_candle, use_container_width=True)

# ── Volume Bar Chart (colour-coded by price direction) ────────────────────────
price_up   = df["Close"] >= df["Open"]
bar_colors = ["rgba(0,229,255,0.33)" if up else "rgba(255,64,129,0.33)"
              for up in price_up]

fig_vol = go.Figure(go.Bar(
    x=df["Date"], y=df["Volume"],
    marker=dict(color=bar_colors),
))
fig_vol.update_layout(
    title="Trading Volume",
    xaxis_title="Date", yaxis_title="Volume", height=300,
)
st.plotly_chart(fig_vol, use_container_width=True)
"""

CODE_STEP4 = """\
import pandas as pd
import plotly.graph_objects as go

# ── 1. Compute Simple Moving Average (SMA) ────────────────────────────────────
n = 20   # rolling window — controlled interactively via st.slider()

sma_series = df["Close"].rolling(
    window     = n,
    min_periods = 1,   # avoids NaN for the first n-1 rows
).mean()

# ── 2. Overlay SMA line on the existing candlestick figure ────────────────────
fig.add_trace(go.Scatter(
    x    = df["Date"],
    y    = sma_series,
    mode = "lines",
    name = f"SMA {n}",
    line = dict(
        color = "#ffd54f",   # warm gold — high contrast on dark theme
        width = 1.8,
        dash  = "solid",
    ),
    hovertemplate = (
        f"<b>SMA {n}</b><br>"
        "<b>Date:</b>  %{x|%Y-%m-%d}<br>"
        "<b>Value:</b> %{y:,.2f}<extra></extra>"
    ),
    opacity = 0.90,
))
"""

CODE_STEP5 = """\
import pandas as pd

# ── 1. Latest & previous session data ────────────────────────────────────────
latest_close = float(df["Close"].iloc[-1])
prev_close   = float(df["Close"].iloc[-2])
pct_change   = ((latest_close - prev_close) / prev_close) * 100

# ── 2. SMA crossover signal ───────────────────────────────────────────────────
n          = 20   # same window used during Feature Engineering (Step 4)
sma_series = df["Close"].rolling(window=n, min_periods=1).mean()
latest_sma = float(sma_series.iloc[-1])

signal = "Bullish 🟢" if latest_close > latest_sma else "Bearish 🔴"

# ── 3. Naive moving-average next-day price forecast ───────────────────────────
# Point estimate : SMA(n) of the last n closing prices
predicted = latest_sma

# Confidence band: ±1 rolling standard deviation (same n-day window)
rolling_std = df["Close"].rolling(window=n, min_periods=1).std()
sigma       = float(rolling_std.iloc[-1])

upper_bound = predicted + sigma   # optimistic scenario
lower_bound = predicted - sigma   # pessimistic scenario

print(f"Signal        : {signal}")
print(f"Predicted P̂  : {predicted:,.2f}")
print(f"Upper (+1σ)   : {upper_bound:,.2f}")
print(f"Lower (−1σ)   : {lower_bound:,.2f}")
"""

# ═══════════════════════════════════════════════════════════════════════════════
# SESSION STATE INITIALISATION
# ═══════════════════════════════════════════════════════════════════════════════
_DEFAULTS: dict = {
    "step"              : 1,
    "df_raw"            : None,
    "df"                : None,
    "col_map"           : {},
    "has_ohlc"          : False,
    "has_vol"           : False,
    "date_col"          : None,
    "open_col"          : None,
    "high_col"          : None,
    "low_col"           : None,
    "close_col"         : None,
    "vol_col"           : None,
    "preprocessing_done": False,
    "file_name"         : None,
    "sma_period"        : 20,
}
for _k, _v in _DEFAULTS.items():
    if _k not in st.session_state:
        st.session_state[_k] = _v

# ═══════════════════════════════════════════════════════════════════════════════
# STEP METADATA
# ═══════════════════════════════════════════════════════════════════════════════
STEPS: dict[int, tuple[str, str]] = {
    1: ("📥", "Data Ingestion"),
    2: ("🛠️", "Preprocessing"),
    3: ("📊", "EDA"),
    4: ("📈", "Feature Eng."),
    5: ("💡", "Insights"),
}

# ═══════════════════════════════════════════════════════════════════════════════
# UI / NAVIGATION HELPERS
# ═══════════════════════════════════════════════════════════════════════════════
def go_to(n: int) -> None:
    st.session_state.step = n
    st.rerun()


def render_stepper() -> None:
    cur   = st.session_state.step
    parts = []
    for i in range(1, 6):
        icon, label = STEPS[i]
        if i < cur:
            state, sym = "completed", "✓"
        elif i == cur:
            state, sym = "active", str(i)
        else:
            state, sym = "upcoming", str(i)
        parts.append(
            f'<div class="step-item">'
            f'  <div class="step-circle {state}">{sym}</div>'
            f'  <div class="step-label {state}">{icon}<br>{label}</div>'
            f'</div>'
        )
        if i < 5:
            ln = "done" if cur > i else "pending"
            parts.append(f'<div class="step-line {ln}"></div>')
    st.markdown(f'<div class="stepper-wrap">{"".join(parts)}</div>', unsafe_allow_html=True)


def render_nav(cur: int, next_disabled: bool = False) -> None:
    """Render Previous / Next step buttons with context-aware labels."""
    st.markdown('<hr class="nav-rule">', unsafe_allow_html=True)
    c_prev, _, c_next = st.columns([2, 5, 2])

    if cur > 1:
        p_icon, p_name = STEPS[cur - 1]
        with c_prev:
            if st.button(f"← {p_icon} {p_name}", key=f"nav_prev_{cur}",
                         use_container_width=True):
                go_to(cur - 1)

    if cur < 5:
        n_icon, n_name = STEPS[cur + 1]
        with c_next:
            if st.button(f"{n_icon} {n_name} →", key=f"nav_next_{cur}",
                         disabled=next_disabled, use_container_width=True):
                go_to(cur + 1)


def render_code_showcase(step_title: str, code: str) -> None:
    """Collapsible expander displaying the step's core Python implementation."""
    st.markdown('<div style="height:.7rem;"></div>', unsafe_allow_html=True)
    with st.expander(f"🔍  Core Implementation Code — {step_title}"):
        st.code(code, language="python")


def step_header(num: int, title: str, desc: str) -> None:
    icon, _ = STEPS[num]
    st.markdown(
        f'<div class="step-badge">{icon} &nbsp; Step {num} of 5</div>',
        unsafe_allow_html=True,
    )
    st.markdown(f'<div class="step-h1">{title}</div>', unsafe_allow_html=True)
    st.markdown(f'<div class="step-p">{desc}</div>', unsafe_allow_html=True)

# ═══════════════════════════════════════════════════════════════════════════════
# PAGE HEADER
# ═══════════════════════════════════════════════════════════════════════════════
st.markdown('<div class="hero-title">📈 Stock Price Analysis System</div>', unsafe_allow_html=True)
st.markdown(
    '<div class="hero-subtitle">Interactive Academic Data Science Pipeline Walkthrough</div>',
    unsafe_allow_html=True,
)
render_stepper()
st.markdown('<hr class="rule">', unsafe_allow_html=True)

cur = st.session_state.step  # convenience alias throughout

# ═══════════════════════════════════════════════════════════════════════════════
# ░░  STEP 1 — DATA INGESTION  ░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░
# ═══════════════════════════════════════════════════════════════════════════════
if cur == 1:
    step_header(
        1, "Data Ingestion",
        "Upload your raw stock-price CSV. The system instantly parses the file and surfaces "
        "a full structural overview — shape, data types, and missing-value counts — so you "
        "can verify the dataset integrity before any transformation begins.",
    )

    uploaded_file = st.file_uploader(
        "Drop your CSV file here, or click to browse",
        type=["csv"],
        help="Expected columns: Date, Open, High, Low, Close, Volume.",
    )

    if uploaded_file is not None:
        # Re-read only when the file changes; otherwise use cached copy
        if st.session_state.file_name != uploaded_file.name:
            try:
                df_raw = pd.read_csv(uploaded_file, encoding="utf-8-sig")
            except Exception as exc:
                st.error(f"❌  Could not read the file: {exc}")
                st.stop()
            st.session_state.df_raw              = df_raw
            st.session_state.file_name           = uploaded_file.name
            st.session_state.preprocessing_done  = False
            st.session_state.df                  = None
        else:
            df_raw = st.session_state.df_raw

        st.success(
            f"✅  **{uploaded_file.name}** loaded — "
            f"{len(df_raw):,} rows × {len(df_raw.columns)} columns"
        )

        # ── Raw overview metrics ──────────────────────────────────────────────
        st.markdown('<br><div class="section-label">Raw Dataset Overview</div>', unsafe_allow_html=True)
        c1, c2, c3, c4 = st.columns(4)
        c1.metric("Total Rows",      f"{len(df_raw):,}")
        c2.metric("Total Columns",   len(df_raw.columns))
        c3.metric("Numeric Columns", len(df_raw.select_dtypes(include="number").columns))
        c4.metric("Missing Values",  f"{df_raw.isnull().sum().sum():,}")

        with st.expander("🔍  Column details & data types"):
            st.dataframe(
                pd.DataFrame({
                    "Column"        : df_raw.columns,
                    "Data Type"     : df_raw.dtypes.values,
                    "Non-Null Count": df_raw.notnull().sum().values,
                    "Null Count"    : df_raw.isnull().sum().values,
                }),
                use_container_width=True, hide_index=True,
            )

        # ── First 5 rows ──────────────────────────────────────────────────────
        st.markdown(
            '<div class="section-label" style="margin-top:1.2rem;">First 5 Rows of Raw Data</div>',
            unsafe_allow_html=True,
        )
        st.dataframe(df_raw.head(5), use_container_width=True, hide_index=False)

    else:
        st.info("☝️  Upload a CSV file above to unlock the full analysis pipeline.")
        st.markdown(
            '<div style="color:#4a5568;font-size:.84rem;margin-top:1.2rem;line-height:1.8;">'
            '<strong style="color:#8892a4;">Expected columns (example):</strong><br>'
            '<code style="color:#00e5ff;">Date, Open, High, Low, Close, Adj Close, Volume</code>'
            '</div>',
            unsafe_allow_html=True,
        )

    render_code_showcase("Data Ingestion", CODE_STEP1)
    render_nav(1, next_disabled=(st.session_state.df_raw is None))

# ═══════════════════════════════════════════════════════════════════════════════
# ░░  STEP 2 — DATA PREPROCESSING  ░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░
# ═══════════════════════════════════════════════════════════════════════════════
elif cur == 2:
    step_header(
        2, "Data Preprocessing",
        "Execute the automated cleaning pipeline to prepare the raw data for analysis. "
        "Every transformation is logged step-by-step — column normalisation, type casting, "
        "volume parsing, chronological sorting — keeping the workflow fully auditable. "
        "Click <strong>▶ Run Preprocessing Pipeline</strong> to proceed.",
    )

    df_raw = st.session_state.df_raw

    # ── Silent preprocessing (always runs so log entries are always accurate) ─
    df     = df_raw.copy()
    df.columns = df.columns.str.strip()
    col_map    = {c.lower(): c for c in df.columns}

    # Accept "Price" as alias for "Close"
    if "price" in col_map and "close" not in col_map:
        df.rename(columns={col_map["price"]: "Close"}, inplace=True)
        df.columns = df.columns.str.strip()
        col_map    = {c.lower(): c for c in df.columns}

    # Parse shorthand volume strings
    if "volume" in col_map:
        df[col_map["volume"]] = parse_volume(df[col_map["volume"]])

    REQUIRED_OHLC = {"date", "open", "high", "low", "close"}
    REQUIRED_VOL  = {"date", "volume"}
    has_ohlc      = REQUIRED_OHLC.issubset(col_map)
    has_vol       = REQUIRED_VOL.issubset(col_map)

    # Column name variables (None-safe)
    date_col = open_col = high_col = low_col = close_col = None
    if has_ohlc:
        date_col  = col_map["date"]
        open_col  = col_map["open"]
        high_col  = col_map["high"]
        low_col   = col_map["low"]
        close_col = col_map["close"]
        df[date_col] = pd.to_datetime(df[date_col], errors="coerce")
        df = df.dropna(subset=[date_col]).sort_values(date_col).reset_index(drop=True)
    vol_col = col_map.get("volume")

    # Diagnostics for log
    missing_total = df_raw.isnull().sum().sum()
    dropped_rows  = len(df_raw) - len(df)
    price_aliased = (
        "price" in {c.lower() for c in df_raw.columns}
        and "close" not in {c.lower() for c in df_raw.columns}
    )
    vol_col_orig = next((c for c in df_raw.columns if c.lower() == "volume"), None)
    vol_converted = (
        vol_col_orig is not None
        and not pd.api.types.is_numeric_dtype(df_raw[vol_col_orig])
    )

    # ── Compose log entries ───────────────────────────────────────────────────
    logs = [
        ("✔", "log-ok",   "Stripping whitespace from column headers &nbsp;→&nbsp; "
                          "<span class='log-ok'>Done</span>"),
        ("✔", "log-ok",   f"Checking for missing values &nbsp;→&nbsp; "
                          f"<span class='log-ok'>Done &nbsp;({missing_total} found)</span>"),
        ("✔", "log-ok",   "Converting <code>Date</code> column → <code>datetime64</code> "
                          "&nbsp;→&nbsp; <span class='log-ok'>Done</span>"),
        ("✔", "log-ok",   "Sorting records into chronological order &nbsp;→&nbsp; "
                          "<span class='log-ok'>Done</span>"),
        ("✔", "log-ok",   f"Dropping rows with unparseable dates &nbsp;→&nbsp; "
                          f"<span class='log-ok'>Done &nbsp;({dropped_rows} row(s) removed)</span>"),
    ]
    if price_aliased:
        logs.append(("ℹ", "log-info",
                     "Detected <code>Price</code> column &nbsp;→&nbsp; aliased as <code>Close</code>"))
    if vol_converted:
        logs.append(("ℹ", "log-info",
                     "Shorthand volume strings detected (e.g. 73.63M) &nbsp;→&nbsp; "
                     "converted to numeric float"))
    if not has_ohlc:
        missing_c = REQUIRED_OHLC - col_map.keys()
        logs.append(("⚠", "log-warn",
                     f"OHLC columns missing: "
                     f"<code>{'</code>, <code>'.join(missing_c)}</code> — some charts will be skipped"))
    logs.append(("✔", "log-ok",
                 f"Pipeline complete &nbsp;→&nbsp; "
                 f"<span class='log-ok'><b>{len(df):,} clean rows</b> ready for analysis</span>"))

    # ── Action button ─────────────────────────────────────────────────────────
    if st.button("▶  Run Preprocessing Pipeline"):
        st.session_state.df                = df
        st.session_state.col_map           = col_map
        st.session_state.has_ohlc          = has_ohlc
        st.session_state.has_vol           = has_vol
        st.session_state.date_col          = date_col
        st.session_state.open_col          = open_col
        st.session_state.high_col          = high_col
        st.session_state.low_col           = low_col
        st.session_state.close_col         = close_col
        st.session_state.vol_col           = vol_col
        st.session_state.preprocessing_done = True
        st.rerun()   # refresh so log & preview appear immediately

    # ── Show results if pipeline was run ──────────────────────────────────────
    if st.session_state.preprocessing_done:
        log_html = "".join(
            f"<div><span class='{cls}'>{icon}&nbsp;</span>"
            f"<strong>{i+1}.</strong>&nbsp; {msg}</div>"
            for i, (icon, cls, msg) in enumerate(logs)
        )
        st.markdown(f'<div class="prep-log">{log_html}</div>', unsafe_allow_html=True)
        st.success("🎉  Preprocessing pipeline finished — dataset is clean and ready for analysis.")

        st.markdown(
            '<br><div class="section-label">Preview — Cleaned Dataset (First 5 Rows)</div>',
            unsafe_allow_html=True,
        )
        st.dataframe(df.head(5), use_container_width=True, hide_index=False)
    else:
        st.info("👆  Click **▶ Run Preprocessing Pipeline** to execute all data-cleaning steps.")

    render_code_showcase("Data Preprocessing & Type Casting", CODE_STEP2)
    render_nav(2, next_disabled=not st.session_state.preprocessing_done)

# ═══════════════════════════════════════════════════════════════════════════════
# ░░  STEP 3 — EXPLORATORY DATA ANALYSIS  ░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░
# ═══════════════════════════════════════════════════════════════════════════════
elif cur == 3:
    # Safety guard
    if st.session_state.df is None or not st.session_state.has_ohlc:
        st.warning("⚠️  Please complete Steps 1 and 2 before proceeding to EDA.")
        if st.button("← 🛠️ Back to Preprocessing", key="guard_back_3"):
            go_to(2)
        st.stop()

    df        = st.session_state.df
    date_col  = st.session_state.date_col
    open_col  = st.session_state.open_col
    high_col  = st.session_state.high_col
    low_col   = st.session_state.low_col
    close_col = st.session_state.close_col
    has_vol   = st.session_state.has_vol
    vol_col   = st.session_state.vol_col

    step_header(
        3, "Exploratory Data Analysis",
        "Visualise raw market behaviour before any feature engineering. "
        "The OHLC candlestick chart reveals price structure (open / high / low / close) "
        "while the volume bars expose trading activity — together they form the observational "
        "foundation of every technical study.",
    )

    # ── OHLC Candlestick ──────────────────────────────────────────────────────
    st.markdown('<div class="section-label">Raw OHLC Candlestick Chart</div>', unsafe_allow_html=True)
    st.plotly_chart(
        build_candlestick(df, date_col, open_col, high_col, low_col, close_col),
        use_container_width=True, config=PLOTLY_CFG,
    )

    # ── Volume bar chart ──────────────────────────────────────────────────────
    if has_vol and vol_col:
        st.markdown(
            '<div class="section-label" style="margin-top:.8rem;">Trading Volume Bar Chart</div>',
            unsafe_allow_html=True,
        )
        st.plotly_chart(
            build_volume_chart(df, date_col, open_col, close_col, vol_col),
            use_container_width=True, config=PLOTLY_CFG,
        )
    else:
        st.warning("⚠️  Volume chart skipped — no `Volume` column detected in the dataset.")

    render_code_showcase("EDA — Candlestick & Volume Charts", CODE_STEP3)
    render_nav(3)

# ═══════════════════════════════════════════════════════════════════════════════
# ░░  STEP 4 — TECHNICAL ANALYSIS & FEATURE ENGINEERING  ░░░░░░░░░░░░░░░░░░░░░
# ═══════════════════════════════════════════════════════════════════════════════
elif cur == 4:
    # Safety guard
    if st.session_state.df is None or not st.session_state.has_ohlc:
        st.warning("⚠️  Please complete Steps 1 and 2 before proceeding to Feature Engineering.")
        if st.button("← 🛠️ Back to Preprocessing", key="guard_back_4"):
            go_to(2)
        st.stop()

    df        = st.session_state.df
    date_col  = st.session_state.date_col
    open_col  = st.session_state.open_col
    high_col  = st.session_state.high_col
    low_col   = st.session_state.low_col
    close_col = st.session_state.close_col

    step_header(
        4, "Technical Analysis & Feature Engineering",
        "Engineer a Simple Moving Average (SMA) feature directly from the Close price series. "
        "Adjust the rolling window with the slider — the chart overlays update in real-time, "
        "revealing how varying the period affects trend smoothing and signal sensitivity.",
    )

    # ── Mathematical definition ───────────────────────────────────────────────
    st.markdown(
        '<div class="section-label">Mathematical Definition — Simple Moving Average</div>',
        unsafe_allow_html=True,
    )
    st.latex(
        r"\text{SMA}_{n}(t) \;=\; \frac{1}{n}\sum_{i=0}^{n-1}P_{t-i}"
        r"\qquad\text{where}\quad P_{t} = \text{Close price at time }t,\;"
        r"n = \text{window period (days)}"
    )

    # ── SMA slider ────────────────────────────────────────────────────────────
    st.markdown('<br><div class="sma-box">', unsafe_allow_html=True)
    st.markdown(
        '<div class="sma-box-label">🟡 Simple Moving Average (SMA) — Period</div>',
        unsafe_allow_html=True,
    )
    sma_period = st.slider(
        "Select SMA period (days)",
        min_value=5, max_value=200, step=1,
        key="sma_period",
        help="Rolling mean of the Close price. Smaller window → more reactive; larger window → smoother trend.",
    )
    st.markdown('</div>', unsafe_allow_html=True)

    # ── Compute SMA ───────────────────────────────────────────────────────────
    sma_label  = f"SMA {sma_period}"
    sma_series = df[close_col].rolling(window=sma_period, min_periods=1).mean()

    # ── Candlestick + SMA overlay ─────────────────────────────────────────────
    st.markdown(
        f'<div class="section-label">Candlestick Chart with {sma_label} Overlay</div>',
        unsafe_allow_html=True,
    )
    fig_sma = build_candlestick(
        df, date_col, open_col, high_col, low_col, close_col,
        title_suffix=f" + {sma_label}",
    )
    fig_sma.add_trace(go.Scatter(
        x=df[date_col], y=sma_series,
        mode="lines", name=sma_label,
        line=dict(color="#ffd54f", width=1.8, dash="solid"),
        hovertemplate=(
            f"<b>{sma_label}</b><br>"
            "<b>Date:</b>  %{x|%Y-%m-%d}<br>"
            "<b>Value:</b> %{y:,.2f}<extra></extra>"
        ),
        opacity=0.90,
    ))
    st.plotly_chart(fig_sma, use_container_width=True, config=PLOTLY_CFG)

    render_code_showcase("SMA Feature Engineering & Chart Overlay", CODE_STEP4)
    render_nav(4)

# ═══════════════════════════════════════════════════════════════════════════════
# ░░  STEP 5 — SMART INSIGHTS & FUTURE FORECASTING  ░░░░░░░░░░░░░░░░░░░░░░░░░░
# ═══════════════════════════════════════════════════════════════════════════════
elif cur == 5:
    # Safety guard
    if st.session_state.df is None or not st.session_state.has_ohlc:
        st.warning("⚠️  Please complete Steps 1 and 2 before viewing Insights.")
        if st.button("← 🛠️ Back to Preprocessing", key="guard_back_5"):
            go_to(2)
        st.stop()

    df         = st.session_state.df
    close_col  = st.session_state.close_col
    date_col   = st.session_state.date_col
    has_vol    = st.session_state.has_vol
    vol_col    = st.session_state.vol_col
    sma_period = st.session_state.sma_period   # persisted from Step 4 slider

    step_header(
        5, "Smart Insights & Future Forecasting",
        "Synthesise everything computed above into actionable intelligence. "
        "The market snapshot captures the latest session's key metrics; the automated "
        "signal classifies momentum relative to the SMA; and the quantitative model "
        "delivers a statistically grounded next-day price forecast.",
    )

    # ── Derived series ────────────────────────────────────────────────────────
    sma_label    = f"SMA {sma_period}"
    sma_series   = df[close_col].rolling(window=sma_period, min_periods=1).mean()
    rolling_std  = df[close_col].rolling(window=sma_period, min_periods=1).std()

    latest_close = float(df[close_col].iloc[-1])
    prev_close   = float(df[close_col].iloc[-2]) if len(df) >= 2 else latest_close
    latest_sma   = float(sma_series.iloc[-1])
    latest_sigma = float(rolling_std.iloc[-1]) if not rolling_std.empty else 0.0
    latest_date  = df[date_col].iloc[-1].strftime("%d %b %Y")
    pct_change   = ((latest_close - prev_close) / prev_close * 100) if prev_close != 0 else 0.0

    latest_vol = "N/A"
    if has_vol and vol_col and vol_col in df.columns:
        raw_vol = df[vol_col].iloc[-1]
        if pd.notna(raw_vol):
            latest_vol = f"{int(raw_vol):,}"

    # ── Market snapshot card ──────────────────────────────────────────────────
    st.markdown('<div class="ins-card">', unsafe_allow_html=True)
    st.markdown('<div class="ins-eye">AI-Powered Analysis</div>', unsafe_allow_html=True)
    st.markdown(f'<div class="ins-h">📋 Market Snapshot — {latest_date}</div>', unsafe_allow_html=True)

    m1, m2, m3 = st.columns(3)
    m1.metric(
        "Latest Close Price",
        f"{latest_close:,.2f}",
        f"{pct_change:+.2f}% vs prev. close",
        delta_color="normal",
        help=f"Closing price on {latest_date}. Delta computed vs prev. close of {prev_close:,.2f}.",
    )
    m2.metric(
        "Latest Volume", latest_vol,
        help="Total shares / contracts traded on the latest session.",
    )
    m3.metric(
        f"Current {sma_label}",
        f"{latest_sma:,.2f}",
        f"Close {'above' if latest_close > latest_sma else 'below'} SMA "
        f"by {abs(latest_close - latest_sma):,.2f}",
        delta_color="normal" if latest_close > latest_sma else "inverse",
        help=f"{sma_period}-day rolling mean of Close on {latest_date}.",
    )

    st.markdown('<hr class="ins-rule">', unsafe_allow_html=True)
    st.markdown('<div class="rec-lbl">🤖 Automated Technical Signal</div>', unsafe_allow_html=True)

    if latest_close > latest_sma:
        st.success(
            f"**🟢 Bullish Signal — {sma_label} Crossover Detected**\n\n"
            f"The latest close price (**{latest_close:,.2f}**) is trading **above** the "
            f"{sma_label} (**{latest_sma:,.2f}**), indicating positive short-to-medium term "
            f"momentum. Consider holding existing positions or monitoring for pullback "
            f"entry opportunities toward the moving average.",
            icon="📈",
        )
    else:
        st.error(
            f"**🔴 Bearish Signal — Price Below {sma_label}**\n\n"
            f"The latest close price (**{latest_close:,.2f}**) has fallen **below** the "
            f"{sma_label} (**{latest_sma:,.2f}**), signalling weakening momentum or a "
            f"developing downtrend. Consider tightening stop-losses and monitoring for a "
            f"confirmed recovery above the moving average before adding to positions.",
            icon="📉",
        )

    st.markdown('</div>', unsafe_allow_html=True)   # close .ins-card

    # ── Next-day forecast card ────────────────────────────────────────────────
    predicted      = latest_sma   # point estimate = current SMA(n)
    upper_bound    = predicted + latest_sigma
    lower_bound    = predicted - latest_sigma
    pred_delta_pct = ((predicted - latest_close) / latest_close * 100) if latest_close != 0 else 0.0

    st.markdown('<div class="fcast-card">', unsafe_allow_html=True)
    st.markdown('<div class="fcast-eye">Quantitative Forecasting</div>', unsafe_allow_html=True)
    st.markdown('<div class="fcast-h">🔮 Next-Day Price Prediction</div>', unsafe_allow_html=True)

    st.markdown('<div class="section-label">Methodology</div>', unsafe_allow_html=True)
    st.latex(
        r"\hat{P}_{t+1} \;=\; \text{SMA}_{n}(t) \;=\; \frac{1}{n}\sum_{i=0}^{n-1}P_{t-i}"
        r"\qquad \sigma_n(t) \;=\; \sqrt{\frac{1}{n}\sum_{i=0}^{n-1}(P_{t-i} - \hat{P})^2}"
    )
    st.markdown(
        f'<div style="font-size:.82rem;color:#8892a4;margin-bottom:1.2rem;line-height:1.75;">'
        f'The <strong>point estimate</strong> equals the current <strong>{sma_label}</strong>. '
        f'The <strong>confidence band</strong> is ±1 rolling standard deviation over the same '
        f'{sma_period}-day window (σ&nbsp;=&nbsp;{latest_sigma:,.2f}), capturing recent price '
        f'dispersion around the trend — wider bands signal higher short-term volatility.</div>',
        unsafe_allow_html=True,
    )

    f1, f2, f3 = st.columns(3)
    f1.metric(
        "📍 Predicted Next Close",
        f"{predicted:,.2f}",
        f"{pred_delta_pct:+.2f}% vs latest close",
        delta_color="normal" if predicted >= latest_close else "inverse",
        help=f"Naive SMA({sma_period}) point estimate. Not a trading recommendation.",
    )
    f2.metric(
        "⬆ Upper Bound  (+1 σ)",
        f"{upper_bound:,.2f}",
        f"+{latest_sigma:,.2f}",
        delta_color="off",
        help=f"Predicted close + 1 rolling std dev ({latest_sigma:,.2f}).",
    )
    f3.metric(
        "⬇ Lower Bound  (−1 σ)",
        f"{lower_bound:,.2f}",
        f"−{latest_sigma:,.2f}",
        delta_color="off",
        help=f"Predicted close − 1 rolling std dev ({latest_sigma:,.2f}).",
    )

    st.markdown(
        '<div style="margin-top:1.4rem;font-size:.74rem;color:#4a5568;line-height:1.78;">'
        '⚠️ <strong style="color:#5a6478;">Disclaimer:</strong> '
        'All signals and forecasts are derived from simple moving-average techniques and are '
        'intended for <em>educational and academic purposes only</em>. They do <em>not</em> '
        'constitute financial advice. Past price behaviour is not indicative of future results. '
        'Always conduct independent research and consult a licensed financial adviser before '
        'making investment decisions.'
        '</div>',
        unsafe_allow_html=True,
    )
    st.markdown('</div>', unsafe_allow_html=True)   # close .fcast-card

    render_code_showcase("Smart Insights & Statistical Forecasting", CODE_STEP5)
    render_nav(5)