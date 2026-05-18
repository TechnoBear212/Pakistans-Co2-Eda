"""
CO2 Emissions & Climate Impact Dashboard – Pakistan
====================================================
Multi-tab Dash application visualizing CO2 trends, provincial
breakdown, sector analysis, and a simple linear forecast.

Run:
    python app.py
Then open: http://127.0.0.1:8050
"""

import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
from dash import Dash, dcc, html, Input, Output
import dash_bootstrap_components as dbc

# ── Load data ─────────────────────────────────────────────────────────────────
df_national   = pd.read_csv("data/national_emissions.csv")
df_sector     = pd.read_csv("data/sector_emissions.csv")
df_provincial = pd.read_csv("data/provincial_emissions.csv")

YEARS     = sorted(df_national["year"].unique())
PROVINCES = sorted(df_provincial["province"].unique())
SECTORS   = sorted(df_sector["sector"].unique())

# ── Color palette ─────────────────────────────────────────────────────────────
COLORS = {
    "bg":          "#0F1923",
    "card":        "#16232E",
    "accent":      "#00C4B4",
    "accent2":     "#F97316",
    "text":        "#E2EAF0",
    "subtext":     "#7A96A8",
    "grid":        "#1E3040",
    "Energy":      "#EF4444",
    "Transport":   "#F97316",
    "Industry":    "#FBBF24",
    "Agriculture": "#22C55E",
    "Waste":       "#8B5CF6",
}
PROVINCE_COLORS = px.colors.qualitative.Safe

PLOT_LAYOUT = dict(
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(0,0,0,0)",
    font=dict(family="Inter, sans-serif", color=COLORS["text"]),
    xaxis=dict(gridcolor=COLORS["grid"], linecolor=COLORS["grid"]),
    yaxis=dict(gridcolor=COLORS["grid"], linecolor=COLORS["grid"]),
    margin=dict(l=40, r=20, t=40, b=40),
    legend=dict(bgcolor="rgba(0,0,0,0)", font=dict(color=COLORS["text"])),
    hoverlabel=dict(bgcolor=COLORS["card"], font_color=COLORS["text"],
                    bordercolor=COLORS["accent"]),
)

# ── App ───────────────────────────────────────────────────────────────────────
app = Dash(
    __name__,
    external_stylesheets=[
        dbc.themes.BOOTSTRAP,
        "https://fonts.googleapis.com/css2?family=Inter:wght@300;400;600;700&display=swap",
    ],
    suppress_callback_exceptions=True,
    title="Pakistan CO2 Dashboard",
)


def card(children):
    return html.Div(children, style={
        "background": COLORS["card"], "borderRadius": "12px",
        "padding": "20px", "marginBottom": "16px",
        "border": f"1px solid {COLORS['grid']}",
    })


def kpi_card(label, value, unit="", delta=None):
    return card(html.Div([
        html.P(label, style={"color": COLORS["subtext"], "fontSize": "0.75rem",
                             "marginBottom": "4px", "textTransform": "uppercase",
                             "letterSpacing": "0.08em"}),
        html.Div([
            html.Span(value, style={"color": COLORS["accent"], "fontSize": "1.7rem",
                                    "fontWeight": "700"}),
            html.Span(f" {unit}", style={"color": COLORS["subtext"], "fontSize": "0.9rem"}),
            html.Span(f"  {delta}" if delta else "", style={"color": COLORS["accent"],
                                                              "fontSize": "0.8rem"}),
        ])
    ]))


TAB_STYLE = {"backgroundColor": COLORS["card"], "color": COLORS["subtext"],
             "border": "none", "borderBottom": f"2px solid {COLORS['grid']}",
             "padding": "10px 20px", "fontFamily": "Inter, sans-serif"}
TAB_SEL   = {**TAB_STYLE, "color": COLORS["accent"],
             "borderBottom": f"2px solid {COLORS['accent']}", "fontWeight": "600"}

# ── Layout ────────────────────────────────────────────────────────────────────
app.layout = html.Div([
    # Header
    html.Div([
        html.Div([
            html.Span("🌍", style={"fontSize": "2rem", "marginRight": "12px"}),
            html.Div([
                html.H1("Pakistan CO₂ Emissions Dashboard",
                        style={"margin": 0, "fontSize": "1.5rem", "fontWeight": "700",
                               "color": COLORS["text"]}),
                html.P("Climate Impact Analysis  ·  2000–2022",
                       style={"margin": 0, "color": COLORS["subtext"], "fontSize": "0.85rem"}),
            ])
        ], style={"display": "flex", "alignItems": "center"}),
        html.Span("Data: World Bank / IEA Reference",
                  style={"color": COLORS["subtext"], "fontSize": "0.75rem"}),
    ], style={
        "display": "flex", "justifyContent": "space-between", "alignItems": "center",
        "background": COLORS["card"], "padding": "16px 28px",
        "borderBottom": f"1px solid {COLORS['grid']}", "marginBottom": "24px",
    }),

    html.Div([
        dcc.Tabs(id="main-tabs", value="tab-national", children=[
            dcc.Tab(label="📈  National Overview",   value="tab-national",
                    style=TAB_STYLE, selected_style=TAB_SEL),
            dcc.Tab(label="🗺️  Provincial Analysis", value="tab-provincial",
                    style=TAB_STYLE, selected_style=TAB_SEL),
            dcc.Tab(label="🏭  Sector Breakdown",    value="tab-sector",
                    style=TAB_STYLE, selected_style=TAB_SEL),
            dcc.Tab(label="🔮  Forecast",             value="tab-forecast",
                    style=TAB_STYLE, selected_style=TAB_SEL),
        ], style={"marginBottom": "20px"}),
        html.Div(id="tab-content"),
    ], style={"maxWidth": "1280px", "margin": "0 auto", "padding": "0 20px 40px"}),

], style={"backgroundColor": COLORS["bg"], "minHeight": "100vh",
          "fontFamily": "Inter, sans-serif", "color": COLORS["text"]})


# ── Tab router ────────────────────────────────────────────────────────────────
@app.callback(Output("tab-content", "children"), Input("main-tabs", "value"))
def render_tab(tab):
    if tab == "tab-national":
        latest = df_national.iloc[-1]
        pct = round(((latest["total_mt_co2e"] - df_national.iloc[0]["total_mt_co2e"])
                     / df_national.iloc[0]["total_mt_co2e"]) * 100, 1)
        return html.Div([
            dbc.Row([
                dbc.Col(kpi_card("Total Emissions (2022)", f"{latest['total_mt_co2e']:.0f}",
                                 "Mt CO₂e", f"▲{pct}% since 2000"), md=3),
                dbc.Col(kpi_card("CO₂ per Capita (2022)", f"{latest['co2_per_capita']:.2f}",
                                 "t/person"), md=3),
                dbc.Col(kpi_card("Population (2022)", f"{latest['population_million']:.0f}",
                                 "million"), md=3),
                dbc.Col(kpi_card("Energy Intensity", f"{latest['energy_intensity']:.4f}",
                                 "Mt/BUSD"), md=3),
            ], className="mb-3"),
            card([
                html.H3("Total CO₂ Emissions Trend",
                        style={"fontSize": "1rem", "marginBottom": "10px"}),
                dcc.Graph(id="nat-trend", config={"displayModeBar": False}),
            ]),
            dbc.Row([
                dbc.Col(card([
                    html.H3("CO₂ per Capita vs Population",
                            style={"fontSize": "0.9rem", "marginBottom": "8px"}),
                    dcc.Graph(id="nat-percapita", config={"displayModeBar": False}),
                ]), md=6),
                dbc.Col(card([
                    html.H3("Emissions vs GDP",
                            style={"fontSize": "0.9rem", "marginBottom": "8px"}),
                    dcc.Graph(id="nat-gdp", config={"displayModeBar": False}),
                ]), md=6),
            ]),
        ])

    elif tab == "tab-provincial":
        return html.Div([
            card([
                html.Label("Select Year", style={"color": COLORS["subtext"],
                                                  "fontSize": "0.8rem", "marginBottom": "6px",
                                                  "display": "block"}),
                dcc.Slider(id="prov-slider", min=YEARS[0], max=YEARS[-1], step=1, value=2022,
                           marks={y: {"label": str(y), "style": {"color": COLORS["subtext"],
                                                                   "fontSize": "0.7rem"}}
                                  for y in YEARS if y % 5 == 0},
                           tooltip={"placement": "bottom", "always_visible": False}),
            ]),
            dbc.Row([
                dbc.Col(card([
                    html.H3("Emissions by Province", style={"fontSize": "0.9rem", "marginBottom": "8px"}),
                    dcc.Graph(id="prov-bar", config={"displayModeBar": False}),
                ]), md=6),
                dbc.Col(card([
                    html.H3("Provincial Share", style={"fontSize": "0.9rem", "marginBottom": "8px"}),
                    dcc.Graph(id="prov-pie", config={"displayModeBar": False}),
                ]), md=6),
            ]),
            card([
                html.H3("Provincial Trends", style={"fontSize": "0.9rem", "marginBottom": "8px"}),
                dcc.Checklist(
                    id="prov-check",
                    options=[{"label": html.Span(p, style={"marginLeft": "5px", "marginRight": "14px",
                                                            "color": COLORS["text"],
                                                            "fontSize": "0.85rem"}),
                               "value": p} for p in PROVINCES],
                    value=PROVINCES, inline=True, style={"marginBottom": "10px"},
                ),
                dcc.Graph(id="prov-trend", config={"displayModeBar": False}),
            ]),
        ])

    elif tab == "tab-sector":
        return html.Div([
            dbc.Row([
                dbc.Col(card([
                    html.H3("Sector Share (2022)", style={"fontSize": "0.9rem", "marginBottom": "8px"}),
                    dcc.Graph(id="sec-pie", config={"displayModeBar": False}),
                ]), md=5),
                dbc.Col(card([
                    html.H3("Stacked Emissions by Year", style={"fontSize": "0.9rem", "marginBottom": "8px"}),
                    dcc.Graph(id="sec-bar", config={"displayModeBar": False}),
                ]), md=7),
            ]),
            card([
                html.H3("Sector Trend Lines", style={"fontSize": "0.9rem", "marginBottom": "8px"}),
                dcc.Checklist(
                    id="sec-check",
                    options=[{"label": html.Span(s, style={"marginLeft": "5px", "marginRight": "14px",
                                                            "color": COLORS["text"], "fontSize": "0.85rem"}),
                               "value": s} for s in SECTORS],
                    value=SECTORS, inline=True, style={"marginBottom": "10px"},
                ),
                dcc.Graph(id="sec-trend", config={"displayModeBar": False}),
            ]),
        ])

    elif tab == "tab-forecast":
        return html.Div([
            card([
                dbc.Row([
                    dbc.Col([
                        html.Label("Forecast Horizon (years beyond 2022)",
                                   style={"color": COLORS["subtext"], "fontSize": "0.85rem",
                                          "marginBottom": "6px", "display": "block"}),
                        dcc.Slider(id="fc-slider", min=3, max=20, step=1, value=10,
                                   marks={n: {"label": f"+{n}y", "style": {"color": COLORS["subtext"],
                                                                            "fontSize": "0.75rem"}}
                                          for n in [3, 5, 10, 15, 20]},
                                   tooltip={"placement": "bottom", "always_visible": False}),
                    ], md=8),
                    dbc.Col([
                        html.Label("Scenario", style={"color": COLORS["subtext"],
                                                       "fontSize": "0.85rem", "marginBottom": "6px",
                                                       "display": "block"}),
                        dcc.RadioItems(
                            id="fc-scenario",
                            options=[
                                {"label": html.Span("BAU (Linear)", style={"marginLeft": "5px",
                                                                             "marginRight": "12px",
                                                                             "color": COLORS["text"]}),
                                 "value": "bau"},
                                {"label": html.Span("Optimistic (−1.5%/yr)", style={"marginLeft": "5px",
                                                                                      "marginRight": "12px",
                                                                                      "color": COLORS["text"]}),
                                 "value": "opt"},
                                {"label": html.Span("Pessimistic (+3%/yr)", style={"marginLeft": "5px",
                                                                                     "color": COLORS["text"]}),
                                 "value": "pes"},
                            ],
                            value="bau", inline=True,
                        ),
                    ], md=4),
                ]),
            ]),
            card([
                html.H3("CO₂ Emissions Forecast", style={"fontSize": "0.9rem", "marginBottom": "8px"}),
                dcc.Graph(id="fc-chart", config={"displayModeBar": False}),
            ]),
            dbc.Row([
                dbc.Col(card([
                    html.P("Projected 2030", style={"color": COLORS["subtext"],
                                                     "fontSize": "0.8rem", "margin": "0 0 4px"}),
                    html.Div(id="fc-kpi-2030"),
                ]), md=4),
                dbc.Col(card([
                    html.P("Projected 2040", style={"color": COLORS["subtext"],
                                                     "fontSize": "0.8rem", "margin": "0 0 4px"}),
                    html.Div(id="fc-kpi-2040"),
                ]), md=4),
                dbc.Col(card([
                    html.P("⚠ Disclaimer", style={"color": COLORS["accent2"],
                                                   "fontWeight": "600", "fontSize": "0.85rem",
                                                   "margin": "0 0 4px"}),
                    html.P("Projections use historical linear trends only. Policy changes, energy "
                           "transitions, and external shocks are not modelled.",
                           style={"color": COLORS["subtext"], "fontSize": "0.8rem", "margin": 0}),
                ]), md=4),
            ]),
        ])
    return html.Div("Unknown tab")


# ── National callbacks ────────────────────────────────────────────────────────
@app.callback(
    Output("nat-trend", "figure"),
    Output("nat-percapita", "figure"),
    Output("nat-gdp", "figure"),
    Input("main-tabs", "value"),
)
def cb_national(tab):
    if tab != "tab-national":
        empty = go.Figure()
        return empty, empty, empty

    # Trend
    z = np.polyfit(df_national["year"], df_national["total_mt_co2e"], 1)
    p = np.poly1d(z)
    trend = go.Figure()
    trend.add_trace(go.Scatter(
        x=df_national["year"], y=df_national["total_mt_co2e"],
        mode="lines+markers", name="Actual",
        line=dict(color=COLORS["accent"], width=2.5),
        fill="tozeroy", fillcolor="rgba(0,196,180,0.08)",
        hovertemplate="<b>%{x}</b><br>%{y:.1f} Mt<extra></extra>",
    ))
    trend.add_trace(go.Scatter(
        x=df_national["year"], y=[p(yr) for yr in df_national["year"]],
        mode="lines", name="Linear Trend",
        line=dict(color=COLORS["accent2"], dash="dash", width=1.5),
        hovertemplate="<b>%{x}</b><br>Trend: %{y:.1f} Mt<extra></extra>",
    ))
    trend.update_layout(**PLOT_LAYOUT, height=310,
                        yaxis_title="Mt CO₂e", xaxis_title="Year")

    # Per capita dual-axis
    pc = make_subplots(specs=[[{"secondary_y": True}]])
    pc.add_trace(go.Bar(x=df_national["year"], y=df_national["co2_per_capita"],
                        name="CO₂/capita (t)", marker_color=COLORS["accent"], opacity=0.75,
                        hovertemplate="<b>%{x}</b><br>%{y:.2f} t<extra></extra>"),
                 secondary_y=False)
    pc.add_trace(go.Scatter(x=df_national["year"], y=df_national["population_million"],
                            name="Population (M)", line=dict(color=COLORS["accent2"], width=2),
                            hovertemplate="<b>%{x}</b><br>%{y:.0f}M<extra></extra>"),
                 secondary_y=True)
    pc.update_layout(**PLOT_LAYOUT, height=270)
    pc.update_yaxes(title_text="t CO₂/person", secondary_y=False, gridcolor=COLORS["grid"])
    pc.update_yaxes(title_text="Population (M)", secondary_y=True, gridcolor=COLORS["grid"])

    # GDP scatter
    gdp = go.Figure(go.Scatter(
        x=df_national["gdp_billion_usd"], y=df_national["total_mt_co2e"],
        mode="markers+text",
        marker=dict(size=8, color=df_national["year"],
                    colorscale="Teal", showscale=True,
                    colorbar=dict(title="Year", thickness=10)),
        text=df_national["year"].astype(str),
        textposition="top center",
        textfont=dict(size=7, color=COLORS["subtext"]),
        hovertemplate="<b>%{text}</b><br>GDP: $%{x:.0f}B<br>CO₂: %{y:.1f} Mt<extra></extra>",
    ))
    gdp.update_layout(**PLOT_LAYOUT, height=270,
                      xaxis_title="GDP (Billion USD)", yaxis_title="Mt CO₂e")

    return trend, pc, gdp


# ── Provincial callbacks ──────────────────────────────────────────────────────
@app.callback(
    Output("prov-bar", "figure"),
    Output("prov-pie", "figure"),
    Input("prov-slider", "value"),
)
def cb_prov_year(yr):
    df_y = df_provincial[df_provincial["year"] == yr].sort_values("mt_co2e")
    bar = go.Figure(go.Bar(
        x=df_y["mt_co2e"], y=df_y["province"], orientation="h",
        marker_color=PROVINCE_COLORS[:len(df_y)],
        hovertemplate="<b>%{y}</b><br>%{x:.1f} Mt<extra></extra>",
    ))
    bar.update_layout(**PLOT_LAYOUT, height=270, xaxis_title="Mt CO₂e")

    pie = go.Figure(go.Pie(
        labels=df_y["province"], values=df_y["mt_co2e"], hole=0.4,
        marker=dict(colors=PROVINCE_COLORS[:len(df_y)]),
        hovertemplate="<b>%{label}</b><br>%{value:.1f} Mt<br>%{percent}<extra></extra>",
    ))
    pie.update_layout(**PLOT_LAYOUT, height=270)
    return bar, pie


@app.callback(Output("prov-trend", "figure"), Input("prov-check", "value"))
def cb_prov_trend(selected):
    fig = go.Figure()
    for i, prov in enumerate(selected or []):
        df_p = df_provincial[df_provincial["province"] == prov]
        fig.add_trace(go.Scatter(
            x=df_p["year"], y=df_p["mt_co2e"], mode="lines+markers", name=prov,
            line=dict(color=PROVINCE_COLORS[i % len(PROVINCE_COLORS)], width=2),
            marker=dict(size=4),
            hovertemplate=f"<b>{prov}</b><br>%{{x}}: %{{y:.1f}} Mt<extra></extra>",
        ))
    fig.update_layout(**PLOT_LAYOUT, height=290, yaxis_title="Mt CO₂e", xaxis_title="Year")
    return fig


# ── Sector callbacks ──────────────────────────────────────────────────────────
@app.callback(
    Output("sec-pie", "figure"),
    Output("sec-bar", "figure"),
    Input("main-tabs", "value"),
)
def cb_sector_overview(tab):
    empty = go.Figure()
    if tab != "tab-sector":
        return empty, empty

    df_latest = df_sector[df_sector["year"] == 2022]
    pie = go.Figure(go.Pie(
        labels=df_latest["sector"], values=df_latest["mt_co2e"], hole=0.45,
        marker_colors=[COLORS[s] for s in df_latest["sector"]],
        hovertemplate="<b>%{label}</b><br>%{value:.1f} Mt<br>%{percent}<extra></extra>",
    ))
    pie.update_layout(**PLOT_LAYOUT, height=290)

    bar = go.Figure()
    for sec in SECTORS:
        df_s = df_sector[df_sector["sector"] == sec]
        bar.add_trace(go.Bar(
            x=df_s["year"], y=df_s["mt_co2e"], name=sec,
            marker_color=COLORS[sec],
            hovertemplate=f"<b>{sec}</b><br>%{{x}}: %{{y:.1f}} Mt<extra></extra>",
        ))
    bar.update_layout(**PLOT_LAYOUT, barmode="stack", height=290,
                      yaxis_title="Mt CO₂e", xaxis_title="Year")
    return pie, bar


@app.callback(Output("sec-trend", "figure"), Input("sec-check", "value"))
def cb_sector_trend(selected):
    fig = go.Figure()
    for sec in (selected or []):
        df_s = df_sector[df_sector["sector"] == sec]
        fig.add_trace(go.Scatter(
            x=df_s["year"], y=df_s["mt_co2e"], mode="lines+markers", name=sec,
            line=dict(color=COLORS[sec], width=2.5), marker=dict(size=5),
            hovertemplate=f"<b>{sec}</b><br>%{{x}}: %{{y:.1f}} Mt<extra></extra>",
        ))
    fig.update_layout(**PLOT_LAYOUT, height=290, yaxis_title="Mt CO₂e", xaxis_title="Year")
    return fig


# ── Forecast callbacks ────────────────────────────────────────────────────────
@app.callback(
    Output("fc-chart", "figure"),
    Output("fc-kpi-2030", "children"),
    Output("fc-kpi-2040", "children"),
    Input("fc-slider", "value"),
    Input("fc-scenario", "value"),
)
def cb_forecast(horizon, scenario):
    x = df_national["year"].values
    y = df_national["total_mt_co2e"].values
    z = np.polyfit(x, y, 1)
    slope, intercept = z

    future_years = list(range(2023, 2023 + horizon))
    last_val = float(y[-1])

    if scenario == "bau":
        future_vals = [float(slope * yr + intercept) for yr in future_years]
        sc_color = COLORS["accent2"]
    elif scenario == "opt":
        future_vals = [last_val * ((1 - 0.015) ** (i + 1)) for i in range(horizon)]
        sc_color = "#22C55E"
    else:
        future_vals = [last_val * ((1 + 0.03) ** (i + 1)) for i in range(horizon)]
        sc_color = "#EF4444"

    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=list(x), y=list(y), mode="lines+markers", name="Historical",
        line=dict(color=COLORS["accent"], width=2.5), marker=dict(size=5),
        hovertemplate="<b>%{x}</b><br>%{y:.1f} Mt<extra></extra>",
    ))
    fig.add_trace(go.Scatter(
        x=future_years, y=[round(v, 1) for v in future_vals],
        mode="lines+markers", name=f"Forecast ({scenario.upper()})",
        line=dict(color=sc_color, width=2, dash="dash"),
        marker=dict(size=5, symbol="diamond"),
        hovertemplate="<b>%{x}</b><br>%{y:.1f} Mt (projected)<extra></extra>",
    ))
    fig.add_trace(go.Scatter(
        x=[2022, future_years[0]], y=[last_val, future_vals[0]],
        mode="lines", line=dict(color=sc_color, width=1, dash="dot"),
        showlegend=False, hoverinfo="skip",
    ))
    fig.update_layout(**PLOT_LAYOUT, height=330, yaxis_title="Mt CO₂e", xaxis_title="Year")

    def kpi_val(target):
        if target in future_years:
            val = future_vals[future_years.index(target)]
        elif scenario == "bau":
            val = slope * target + intercept
        else:
            return html.Span("Outside range", style={"color": COLORS["subtext"]})
        return html.Div([
            html.Span(f"{val:.0f}", style={"color": sc_color, "fontSize": "1.8rem",
                                            "fontWeight": "700"}),
            html.Span(" Mt CO₂e", style={"color": COLORS["subtext"], "fontSize": "0.85rem"}),
        ])

    return fig, kpi_val(2030), kpi_val(2040)


if __name__ == "__main__":
    app.run(debug=True)
