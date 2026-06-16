import streamlit as st
import plotly.graph_objects as go
import plotly.express as px
from plotly.subplots import make_subplots
import pandas as pd
import numpy as np

# ─── PAGE CONFIG ────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="NayePankh Foundation — Impact Dashboard",
    page_icon=" ",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ─── SESSION STATE DEFAULTS ──────────────────────────────────────────────────
if "primary" not in st.session_state:
    st.session_state.primary   = "#E27CA6"
if "secondary" not in st.session_state:
    st.session_state.secondary = "#F4A3C8"
if "accent" not in st.session_state:
    st.session_state.accent    = "#F8D5E6"
if "show_grid" not in st.session_state:
    st.session_state.show_grid = True

# ─── RAW DATA ───────────────────────────────────────────────────────────────
YEARS = [2019, 2020, 2021, 2022, 2023, 2024]

yearly_raw = {
    "year":           YEARS,
    "funds_cr":       [1.8, 2.3, 3.1, 4.7, 7.2, 12.4],
    "beneficiaries":  [12400, 18900, 31200, 56800, 98400, 184000],
    "volunteers":     [320, 480, 710, 1100, 1850, 3200],
    "programs":       [8, 11, 16, 24, 35, 47],
    "states":         [2, 3, 3, 4, 5, 6],
    "female_pct":     [38, 41, 45, 49, 53, 57],
    "rural_pct":      [44, 47, 51, 55, 58, 62],
    "satisfaction":   [72, 74, 78, 82, 86, 91],
    "volunteer_hours":[18400, 24600, 38200, 61800, 97400, 152000],
}
df_yearly = pd.DataFrame(yearly_raw)

programs_raw = []
program_list = [
    ("Education & Scholarships", "", [4200,6800,11200,19400,32000,54000], [0.32,0.30,0.31,0.32,0.31,0.32]),
    ("Women Empowerment",        "",  [2800,4100, 7400,13200,22800,38000], [0.22,0.23,0.24,0.24,0.24,0.24]),
    ("Digital Literacy",         "", [1800,3200, 5400, 9800,17200,31000], [0.15,0.16,0.17,0.17,0.18,0.18]),
    ("Mental Health",            "", [1400,2200, 3800, 7200,13600,26000], [0.12,0.12,0.12,0.12,0.13,0.13]),
    ("Skill Development",        "", [1200,1800, 2800, 5400, 9800,22000], [0.11,0.11,0.10,0.10,0.10,0.08]),
    ("Environmental Drives",     "", [1000,1200, 1600, 2800, 4400, 9000], [0.08,0.08,0.07,0.06,0.05,0.05]),
]
for name, icon, benes, fund_share in program_list:
    for i, yr in enumerate(YEARS):
        budget = round(yearly_raw["funds_cr"][i] * fund_share[i] * 10000000)
        spent  = round(budget * np.random.uniform(0.82, 0.97))
        target = round(benes[i] * 1.1)
        programs_raw.append({
            "program": name, "icon": icon, "year": yr,
            "beneficiaries": benes[i], "budget": budget,
            "spent": spent, "target": target,
            "pct_budget": round(spent/budget*100,1),
            "pct_target": round(benes[i]/target*100,1),
        })
df_programs = pd.DataFrame(programs_raw)

states_raw = {
    "state":         ["Uttar Pradesh","Delhi","Bihar","Maharashtra","Rajasthan","Madhya Pradesh"],
    "beneficiaries": [62000, 41000, 32000, 24000, 15000, 10000],
    "programs":      [18, 14, 10, 8, 5, 3],
    "urban_pct":     [38, 72, 28, 61, 34, 41],
    "top_program":   ["Education","Digital Literacy","Women Empowerment",
                      "Skill Development","Education","Women Empowerment"],
}
df_states = pd.DataFrame(states_raw)

monthly_raw = {
    "month": ["Jan","Feb","Mar","Apr","May","Jun",
              "Jul","Aug","Sep","Oct","Nov","Dec"],
}
for yr in YEARS:
    base = yearly_raw["volunteer_hours"][YEARS.index(yr)] / 12
    monthly_raw[str(yr)] = [round(base * np.random.uniform(0.7, 1.4)) for _ in range(12)]
df_monthly = pd.DataFrame(monthly_raw)

# ─── HELPERS ────────────────────────────────────────────────────────────────
def layout(title=""):
    grid = st.session_state.show_grid
    return dict(
        paper_bgcolor="#050B16",
        plot_bgcolor ="#0B1322",
        font=dict(color="#E4F7E9", size=12),
        title=dict(text=title, font=dict(color=st.session_state.primary, size=14), x=0.01),
        xaxis=dict(gridcolor="#11243A" if grid else "rgba(0,0,0,0)", color="#F8D5E6",
                   showgrid=grid, zeroline=False),
        yaxis=dict(gridcolor="#11243A" if grid else "rgba(0,0,0,0)", color="#F8D5E6",
                   showgrid=grid, zeroline=False),
        legend=dict(bgcolor="#0B1322", bordercolor="#11243A", borderwidth=1,
                    font=dict(color="#E4F7E9")),
        margin=dict(l=24, r=24, t=44, b=24),
        hoverlabel=dict(bgcolor="#0C1A2F", font_color="#E4F7E9", bordercolor="#11243A"),
    )

def kpi_card(label, value, delta, delta_label, color):
    sign = "▲" if delta >= 0 else "▼"
    badge_color = "#F8D5E6" if delta >= 0 else "#F4A3C8"
    return f"""
    <div style="background:#0B1322;border:1px solid #122B4C;border-radius:12px;
                padding:20px 18px;border-top:3px solid {color};">
        <div style="color:#F8D5E6;font-size:10px;letter-spacing:0.15em;
                    text-transform:uppercase;margin-bottom:6px;">{label}</div>
        <div style="color:{color};font-size:28px;font-weight:700;
                    letter-spacing:-0.02em;line-height:1;">{value}</div>
        <div style="margin-top:8px;">
            <span style="background:{badge_color}22;color:{badge_color};
                         border-radius:4px;padding:2px 7px;font-size:11px;font-weight:600;">
                {sign} {abs(delta)}% {delta_label}
            </span>
        </div>
    </div>"""

def hex_to_rgba(hex_color, alpha):
    hex_color = hex_color.lstrip("#")
    if len(hex_color) == 3:
        hex_color = ''.join([c*2 for c in hex_color])
    r = int(hex_color[0:2], 16)
    g = int(hex_color[2:4], 16)
    b = int(hex_color[4:6], 16)
    return f"rgba({r}, {g}, {b}, {alpha})"

# ─── CSS ────────────────────────────────────────────────────────────────────
st.markdown("""
<style>
  [data-testid="stAppViewContainer"] { background:#050B16; }
  [data-testid="stSidebar"]          { background:#081528; border-right:1px solid #122B4C; }
  [data-testid="stHeader"]           { background:transparent; }
  .block-container                   { padding:1.5rem 2rem 2rem; }
  section[data-testid="stSidebar"] .stMarkdown p { color:#F8D5E6; font-size:12px; }
  div[data-testid="stExpander"]      { background:#081F34; border:1px solid #122B4C;
                                       border-radius:8px; }
  .stSelectbox label, .stMultiSelect label,
  .stSlider label, .stRadio label    { color:#F8D5E6 !important; font-size:12px; }
  .stSlider [data-baseweb="slider"]  { margin-top:4px; }
  div[data-testid="metric-container"] { background:#081F34; border:1px solid #922B5C;
                                        border-radius:8px; padding:12px; }
  .stDataFrame                        { background:#081F34; color:#F8D5E6; }
  hr                                  { border-color:#922B5C; }
  .stTabs [data-baseweb="tab-list"]   { background:#081F34; border-radius:8px; gap:4px; }
  .stTabs [data-baseweb="tab"]        { background:transparent; color:#F4A3C8;
                                        border-radius:6px; padding:6px 16px; }
  .stTabs [aria-selected="true"]      { background:#301C36 !important; color:#F8D5E6 !important; }
  .stButton > button                  { background:#0B1F34; color:#F8D5E6;
                                        border:1px solid #922B5C; border-radius:8px; }
  .stButton > button:hover            { border-color:#F4A3C8; color:#F4A3C8; }
</style>
""", unsafe_allow_html=True)

# ─── SIDEBAR ────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown(f"""
    <div style="text-align:center;padding:16px 0 8px;">
        <div style="font-size:36px;"></div>
        <div style="color:#E4F7E9;font-size:16px;font-weight:700;letter-spacing:0.05em;">
            NayePankh</div>
        <div style="color:#F4A3C8;font-size:10px;letter-spacing:0.12em;
                    text-transform:uppercase;">Foundation · India</div>
    </div>
    <hr style="border-color:#122B4C;margin:8px 0 16px;">
    """, unsafe_allow_html=True)

    # ── Theme
    st.markdown("<div style='color:#F8D5E6;font-size:13px;font-weight:600;"
                "margin-bottom:8px;'></div>", unsafe_allow_html=True)

    st.markdown("<div style='height:8px'></div>", unsafe_allow_html=True)

    st.download_button(" CSV",
        data=df_yearly.to_csv(index=False),
        file_name="nayepankh_data.csv",
        mime="text/csv")

    st.markdown("""
    <hr style="border-color:#E5D7DD;margin:16px 0 8px;">
    <div style="color:#F8D5E6;font-size:10px;line-height:1.6;">
        Data: NayePankh MIS · FY2019–FY2024<br>
        Figures in Indian Rupees (₹)<br>
        Last updated: Dec 31, 2024
    </div>""", unsafe_allow_html=True)

year_range = (2019, 2024)
prog_opts = [p[0] for p in program_list]
sel_programs = prog_opts
sel_states = df_states["state"].tolist()

# ─── FILTER DATA ─────────────────────────────────────────────────────────────
yr_mask   = (df_yearly["year"] >= year_range[0]) & (df_yearly["year"] <= year_range[1])
df_y      = df_yearly[yr_mask].copy()
df_p      = df_programs[
    df_programs["year"].between(*year_range) &
    df_programs["program"].isin(sel_programs if sel_programs else prog_opts)
].copy()
df_s      = df_states[df_states["state"].isin(sel_states if sel_states else df_states["state"].tolist())].copy()

P  = st.session_state.primary
S  = st.session_state.secondary
AC = st.session_state.accent
PALETTE = [P, S, AC, "#F8D8E6", "#F5B9D4", "#F1A7C9"]

# ─── HEADER ──────────────────────────────────────────────────────────────────
st.markdown(f"""
<div style="display:flex;justify-content:space-between;align-items:flex-start;
            margin-bottom:4px;">
  <div>
    <h1 style="color:#E4F7E9;font-size:22px;font-weight:700;margin:0;letter-spacing:-0.01em;">
         NayePankh Foundation — Impact Dashboard
    </h1>
    <p style="color:#F4A3C8;font-size:12px;margin:2px 0 0;">
        Youth Empowerment · Education · Women Upliftment · India
    </p>
  </div>
  <div style="text-align:right;">
    <span style="background:rgba(242,160,192,0.18);color:#F4A3C8;border-radius:20px;
                 padding:4px 12px;font-size:11px;font-weight:600;">
        ● LIVE DATA
    </span>
    <div style="color:#F8D5E6;font-size:11px;margin-top:4px;">
        FY{year_range[0]} – FY{year_range[1]}
    </div>
  </div>
</div>
<div style="height:2px;background:linear-gradient(90deg,{P},{S},{AC},transparent);
            border-radius:2px;margin-bottom:20px;"></div>
""", unsafe_allow_html=True)

# ─── TABS ────────────────────────────────────────────────────────────────────
tab1, tab2, tab3 = st.tabs([
    " Overview & Trends",
    " Programs Analysis",
    " Year-on-Year Patterns"
])

# ══════════════════════════════════════════════════════════════
# TAB 1 — OVERVIEW & TRENDS
# ══════════════════════════════════════════════════════════════
with tab1:
    # KPI CARDS
    latest = df_y.iloc[-1]
    prev   = df_y.iloc[-2] if len(df_y) > 1 else df_y.iloc[-1]
    total_funds = df_y["funds_cr"].sum()
    total_benes = df_y["beneficiaries"].sum()

    d_funds = round((latest.funds_cr - prev.funds_cr) / prev.funds_cr * 100, 1)
    d_benes = round((latest.beneficiaries - prev.beneficiaries) / prev.beneficiaries * 100, 1)
    d_vols  = round((latest.volunteers - prev.volunteers) / prev.volunteers * 100, 1)
    d_progs = int(latest.programs - prev.programs)

    c1,c2,c3,c4 = st.columns(4)
    with c1:
        st.markdown(kpi_card("Total Funds Mobilised",
            f"₹{total_funds:.1f} Cr", d_funds, "YoY", P), unsafe_allow_html=True)
    with c2:
        st.markdown(kpi_card("Lives Impacted",
            f"{total_benes:,}", d_benes, "YoY", S), unsafe_allow_html=True)
    with c3:
        st.markdown(kpi_card("Active Volunteers",
            f"{int(latest.volunteers):,}", d_vols, "YoY", AC), unsafe_allow_html=True)
    with c4:
        st.markdown(kpi_card("Active Programs",
            str(int(latest.programs)), d_progs, "new", S), unsafe_allow_html=True)

    st.markdown("<div style='height:16px'></div>", unsafe_allow_html=True)

    # ROW 2: Funds Growth + Beneficiaries Trend
    c1, c2 = st.columns([3, 2])
    with c1:
        fig = go.Figure()
        fig.add_trace(go.Bar(
            x=df_y["year"], y=df_y["funds_cr"],
            marker=dict(color=P, line=dict(color=P, width=1)),
            name="Funds (₹ Cr)",
            hovertemplate="FY%{x}<br>₹%{y:.1f} Crore<extra></extra>"
        ))
        fig.add_trace(go.Scatter(
            x=df_y["year"], y=df_y["funds_cr"],
            mode="lines+markers",
            line=dict(color=P, width=2, dash="dot"),
            marker=dict(size=6, color=P),
            name="Trend",
            hovertemplate="FY%{x}: ₹%{y:.1f} Cr<extra></extra>"
        ))
        fig.update_layout(**layout("Funds Mobilised Over Years (₹ Crore)"),
                          barmode="group", showlegend=True)
        st.plotly_chart(fig, use_container_width=True)

    with c2:
        labels = [p[0].split(" &")[0] for p in program_list]
        vals   = df_p.groupby("program")["beneficiaries"].sum().reindex(
                     [p[0] for p in program_list]).fillna(0).tolist()
        pie_colors = [
            P,
            hex_to_rgba(P, 0.8),
            hex_to_rgba(P, 0.65),
            hex_to_rgba(P, 0.5),
            hex_to_rgba(P, 0.35),
            hex_to_rgba(P, 0.2)
        ]
        fig = go.Figure(go.Pie(
            labels=labels, values=vals,
            hole=0.55,
            marker=dict(colors=pie_colors, line=dict(color="#0B1322", width=2)),
            textinfo="percent", textfont=dict(color="#E4F7E9", size=11),
            hovertemplate="%{label}<br>%{value:,} beneficiaries<br>%{percent}<extra></extra>"
        ))
        fig.add_annotation(text=f"<b>{sum(vals):,.0f}</b><br><span style='font-size:9'>Beneficiaries</span>",
                           x=0.5, y=0.5, showarrow=False,
                           font=dict(color="#E4F7E9", size=13), align="center")
        pie_layout = layout("Program Area Share")
        pie_layout["legend"].update(
            orientation="v", x=1.02, y=0.5,
            font=dict(size=10), bgcolor="#0B1322"
        )
        fig.update_layout(**pie_layout, showlegend=True)
        st.plotly_chart(fig, use_container_width=True)

    # ROW 3: Beneficiary Growth Line + Gender/Rural Trend
    c1, c2 = st.columns(2)
    with c1:
        fig = go.Figure()
        fig.add_trace(go.Scatter(
            x=df_y["year"], y=df_y["beneficiaries"],
            fill="tozeroy",
            fillcolor=hex_to_rgba(P, 0.16),
            line=dict(color=P, width=2.5),
            mode="lines+markers",
            marker=dict(size=7, color=P, symbol="circle"),
            name="Beneficiaries",
            hovertemplate="FY%{x}<br>%{y:,} beneficiaries<extra></extra>"
        ))
        # Add growth rate on secondary axis
        growth = df_y["beneficiaries"].pct_change() * 100
        fig.add_trace(go.Scatter(
            x=df_y["year"], y=growth,
            mode="lines+markers",
            line=dict(color=hex_to_rgba(P, 0.75), width=1.5, dash="dot"),
            marker=dict(size=5, color=hex_to_rgba(P, 0.75)),
            name="Growth Rate %",
            yaxis="y2",
            hovertemplate="FY%{x}<br>Growth: %{y:.1f}%<extra></extra>"
        ))
        fig.update_layout(**layout("Beneficiary Growth & Rate"),
            yaxis2=dict(overlaying="y", side="right", color=P,
                        showgrid=False, ticksuffix="%"))
        st.plotly_chart(fig, use_container_width=True)

    with c2:
        fig = go.Figure()
        fig.add_trace(go.Scatter(
            x=df_y["year"], y=df_y["female_pct"],
            mode="lines+markers+text",
            line=dict(color=P, width=2),
            marker=dict(size=7, color=P),
            text=[f"{v}%" for v in df_y["female_pct"]],
            textposition="top center", textfont=dict(size=10, color=P),
            name="Female Beneficiaries %",
            hovertemplate="FY%{x}: %{y}% female<extra></extra>"
        ))
        fig.add_trace(go.Scatter(
            x=df_y["year"], y=df_y["rural_pct"],
            mode="lines+markers+text",
            line=dict(color=hex_to_rgba(P, 0.75), width=2),
            marker=dict(size=7, color=hex_to_rgba(P, 0.75)),
            text=[f"{v}%" for v in df_y["rural_pct"]],
            textposition="bottom center", textfont=dict(size=10, color=hex_to_rgba(P, 0.75)),
            name="Rural Beneficiaries %",
            hovertemplate="FY%{x}: %{y}% rural<extra></extra>"
        ))
        trends_layout = layout("Gender & Rural Inclusion Trends (%)")
        trends_layout["yaxis"].update(range=[30,70], ticksuffix="%")
        fig.update_layout(**trends_layout)
        st.plotly_chart(fig, use_container_width=True)

    # ROW 4: Volunteer Hours Monthly Heatmap + Satisfaction
    c1, c2 = st.columns([3, 2])
    with c1:
        avail_years = [str(y) for y in YEARS if year_range[0] <= y <= year_range[1]]
        heat_data = [[df_monthly[yr][i] for yr in avail_years] for i in range(12)]
        fig = go.Figure(go.Heatmap(
            z=heat_data,
            x=avail_years,
            y=df_monthly["month"],
            colorscale=[[0, "#07101B"], [0.5, hex_to_rgba(P, 0.55)], [1, P]],
            hoverongaps=False,
            hovertemplate="Year: %{x}<br>Month: %{y}<br>Hours: %{z:,}<extra></extra>",
            colorbar=dict(tickfont=dict(color="#F6D2E5"), outlinewidth=0,
                          bgcolor="#0B1322")
        ))
        fig.update_layout(**layout("Monthly Volunteer Hours — Pattern Heatmap"))
        st.plotly_chart(fig, use_container_width=True)

    with c2:
        fig = go.Figure(go.Indicator(
            mode="gauge+number+delta",
            value=int(latest.satisfaction),
            delta=dict(reference=int(prev.satisfaction),
                       increasing=dict(color=S),
                       decreasing=dict(color=hex_to_rgba(P, 0.4))),
            number=dict(suffix="%", font=dict(color=P, size=36)),
            gauge=dict(
                axis=dict(range=[50,100], tickcolor="#F8D5E6",
                          tickfont=dict(color="#F8D5E6")),
                bar=dict(color=P, thickness=0.25),
                bgcolor="#0B1322",
                bordercolor="#11243A",
                steps=[
                    dict(range=[50,70], color=hex_to_rgba(AC, 0.18)),
                    dict(range=[70,85], color=hex_to_rgba(S, 0.18)),
                    dict(range=[85,100], color=hex_to_rgba(P, 0.18)),
                ],
                threshold=dict(line=dict(color=P, width=3), value=85)
            )
        ))
        gauge_layout = layout("Beneficiary Satisfaction Score")
        gauge_layout.update(height=280, font=dict(color="#E4F7E9"))
        fig.update_layout(**gauge_layout)
        st.plotly_chart(fig, use_container_width=True)

# ══════════════════════════════════════════════════════════════
# TAB 2 — PROGRAMS ANALYSIS
# ══════════════════════════════════════════════════════════════
with tab2:
    # Program trend lines
    c1, c2 = st.columns(2)
    with c1:
        fig = go.Figure()
        for i, prog in enumerate(sel_programs or prog_opts):
            d = df_p[df_p["program"] == prog].sort_values("year")
            fig.add_trace(go.Scatter(
                x=d["year"], y=d["beneficiaries"],
                mode="lines+markers",
                name=prog.split(" &")[0],
                line=dict(color=P, width=2),
                marker=dict(size=6, color=P),
                hovertemplate=f"{prog}<br>FY%{{x}}: %{{y:,}} beneficiaries<extra></extra>"
            ))
        fig.update_layout(**layout("Beneficiary Trends by Program Area"))
        st.plotly_chart(fig, use_container_width=True)

    with c2:
        # Budget vs Spend grouped bar — latest year
        latest_yr = df_p["year"].max()
        dp = df_p[df_p["year"] == latest_yr].copy()
        fig = go.Figure()
        fig.add_trace(go.Bar(
            name="Budget Allocated",
            x=dp["program"].str.split(" &").str[0],
            y=dp["budget"] / 100000,
            marker_color=hex_to_rgba(P, 0.53),
            hovertemplate="%{x}<br>Budget: ₹%{y:.1f}L<extra></extra>"
        ))
        fig.add_trace(go.Bar(
            name="Amount Spent",
            x=dp["program"].str.split(" &").str[0],
            y=dp["spent"] / 100000,
            marker_color=hex_to_rgba(P, 0.55),
            hovertemplate="%{x}<br>Spent: ₹%{y:.1f}L<extra></extra>"
        ))
        bar_layout = layout(f"Budget vs Actual Spend — FY{latest_yr} (₹ Lakhs)")
        bar_layout["xaxis"].update(tickangle=-25, tickfont=dict(size=9))
        fig.update_layout(**bar_layout, barmode="group")
        st.plotly_chart(fig, use_container_width=True)

    # Outcome target completion
    st.markdown(f"<div style='color:{P};font-size:13px;font-weight:600;"
                f"margin:8px 0 12px;'>Program Outcome Completion — FY{latest_yr}</div>",
                unsafe_allow_html=True)

    for _, row in dp.iterrows():
        pct = row["pct_target"]
        color = S if pct >= 85 else (AC if pct >= 65 else st.session_state.secondary)
        status = "On Track" if pct >= 85 else ("Watch" if pct >= 65 else "At Risk")
        col1, col2, col3, col4 = st.columns([3, 1, 4, 1])
        with col1:
            st.markdown(f"<div style='color:#F8D5E6;font-size:12px;padding-top:6px;'>"
                        f"{row['icon']} {row['program']}</div>", unsafe_allow_html=True)
        with col2:
            st.markdown(f"<div style='color:{color};font-size:12px;font-weight:700;"
                        f"padding-top:6px;'>{pct}%</div>", unsafe_allow_html=True)
        with col3:
            st.progress(int(pct))
        with col4:
            badge = f"<span style='background:{color}22;color:{color};border-radius:4px;" \
                    f"padding:2px 8px;font-size:10px;font-weight:600;'>{status}</span>"
            st.markdown(badge, unsafe_allow_html=True)

    # Stacked area — cumulative program beneficiaries
    st.markdown("<div style='height:8px'></div>", unsafe_allow_html=True)
    fig = go.Figure()
    for i, prog in enumerate(sel_programs or prog_opts):
        d = df_p[df_p["program"] == prog].sort_values("year")
        fill_color = hex_to_rgba(P, 0.2 + (i * 0.08))
        fig.add_trace(go.Scatter(
            x=d["year"], y=d["beneficiaries"],
            mode="lines", stackgroup="one",
            name=prog.split(" &")[0],
            fillcolor=fill_color,
            line=dict(color=P, width=1),
            hovertemplate=f"{prog}<br>FY%{{x}}: %{{y:,}}<extra></extra>"
        ))
    fig.update_layout(**layout("Cumulative Beneficiary Stack — All Programs"))
    st.plotly_chart(fig, use_container_width=True)

# TAB 4 — YEAR-ON-YEAR PATTERNS
# ══════════════════════════════════════════════════════════════
with tab3:
    # YoY comparison table
    st.markdown(f"<div style='color:{P};font-size:13px;font-weight:600;"
                f"margin-bottom:12px;'>Year-on-Year Comparison Table</div>",
                unsafe_allow_html=True)

    df_table = df_y[["year","funds_cr","beneficiaries","volunteers","programs","states",
                      "female_pct","rural_pct","satisfaction"]].copy()
    df_table.columns = ["Year","Funds (₹Cr)","Beneficiaries","Volunteers",
                        "Programs","States","Female %","Rural %","Satisfaction %"]
    df_table["Year"] = df_table["Year"].astype(str)
    st.dataframe(df_table.set_index("Year").T, use_container_width=True)

    # Growth rates heatmap
    growth_df = df_y[["year","funds_cr","beneficiaries","volunteers","programs"]].copy()
    growth_df = growth_df.set_index("year")
    growth_pct = growth_df.pct_change() * 100
    growth_pct.columns = ["Funds","Beneficiaries","Volunteers","Programs"]

    fig = go.Figure(go.Heatmap(
        z=growth_pct.values.tolist(),
        x=growth_pct.columns.tolist(),
        y=[str(y) for y in growth_pct.index],
        colorscale=[[0,"#07101B"],[0.5, hex_to_rgba(S, 0.53)],[1, S]],
        zmid=0,
        text=[[f"{v:.1f}%" for v in row] for row in growth_pct.values],
        texttemplate="%{text}",
        textfont=dict(color="#F8D5E6", size=12),
        hovertemplate="FY%{y} — %{x}<br>Growth: %{z:.1f}%<extra></extra>",
        colorbar=dict(ticksuffix="%", tickfont=dict(color="#F8D5E6"), outlinewidth=0)
    ))
    fig.update_layout(**layout("Year-on-Year Growth Rate Heatmap (%)"))
    st.plotly_chart(fig, use_container_width=True)

    # Radar comparison
    c1, c2, c3 = st.columns([2, 2, 3])
    with c1:
        yr_a = st.selectbox("Year A", df_y["year"].tolist(), index=0)
    with c2:
        yr_b = st.selectbox("Year B", df_y["year"].tolist(), index=len(df_y)-1)

    row_a = df_y[df_y["year"] == yr_a].iloc[0]
    row_b = df_y[df_y["year"] == yr_b].iloc[0]

    max_vals = dict(
        funds_cr=df_y["funds_cr"].max(),
        beneficiaries=df_y["beneficiaries"].max(),
        volunteers=df_y["volunteers"].max(),
        programs=df_y["programs"].max(),
        female_pct=100,
        rural_pct=100,
        satisfaction=100
    )
    radar_labels = ["Funds","Beneficiaries","Volunteers",
                    "Programs","Female %","Rural %","Satisfaction"]
    keys = list(max_vals.keys())

    def norm(row): return [round(row[k]/max_vals[k]*100,1) for k in keys]

    fig = go.Figure()
    for row, color, name in [(row_a, P, f"FY{yr_a}"), (row_b, hex_to_rgba(P, 0.7), f"FY{yr_b}")]:
        vals = norm(row)
        if color.startswith("rgba"):
            fill_color = color.replace("0.7)", "0.2)") if color.endswith(")") else color
        else:
            fill_color = hex_to_rgba(color, 0.2)
        fig.add_trace(go.Scatterpolar(
            r=vals + [vals[0]],
            theta=radar_labels + [radar_labels[0]],
            fill="toself",
            fillcolor=fill_color,
            line=dict(color=color, width=2),
            name=name,
            hovertemplate="%{theta}: %{r:.1f}<extra></extra>"
        ))
    fig.update_layout(
        **layout(f"Multi-Metric Radar — FY{yr_a} vs FY{yr_b}"),
        polar=dict(
            bgcolor="#0B1322",
            angularaxis=dict(color="#F8D5E6", gridcolor="#11243A",
                             tickfont=dict(size=11, color="#F8D5E6")),
            radialaxis=dict(color="#F8D5E6", gridcolor="#11243A",
                            range=[0,100], tickfont=dict(size=9, color="#F8D5E6"))
        )
    )
    st.plotly_chart(fig, use_container_width=True)

    # Correlation scatter: Funds vs Beneficiaries
    c1, c2 = st.columns(2)
    with c1:
        fig = px.scatter(
            df_y, x="funds_cr", y="beneficiaries",
            text="year", size="volunteers",
            color="satisfaction",
            color_continuous_scale=[[0, hex_to_rgba(P, 0.33)], [1, P]],
            size_max=40,
        )
        fig.update_traces(
            textposition="top center",
            textfont=dict(color="#F8D5E6", size=10),
            marker=dict(line=dict(color="#0B1322", width=1)),
            hovertemplate="FY%{text}<br>₹%{x:.1f}Cr → %{y:,} beneficiaries<extra></extra>"
        )
        fig.update_layout(**layout("Funds vs Beneficiaries (bubble = volunteers)"),
                          coloraxis_colorbar=dict(title="Satisfaction",
                                                  tickfont=dict(color="#F6D2E5")))
        st.plotly_chart(fig, use_container_width=True)

    with c2:
        fig = go.Figure()
        metrics = ["female_pct","rural_pct","satisfaction"]
        names   = ["Female %","Rural %","Satisfaction %"]
        colors  = [P, hex_to_rgba(P, 0.75), hex_to_rgba(P, 0.5)]
        for m, nm, cl in zip(metrics, names, colors):
            fig.add_trace(go.Scatter(
                x=df_y["year"], y=df_y[m],
                mode="lines+markers",
                name=nm,
                line=dict(color=cl, width=2),
                marker=dict(size=6, color=cl),
                hovertemplate=f"{nm}<br>FY%{{x}}: %{{y}}%<extra></extra>"
            ))
        metric_layout = layout("Inclusion & Quality Metrics Over Time (%)")
        metric_layout["yaxis"].update(ticksuffix="%")
        fig.update_layout(**metric_layout)
        st.plotly_chart(fig, use_container_width=True)

