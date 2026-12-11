import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

# ==========================================
# PAGE CONFIG
# ==========================================

st.set_page_config(
    page_title="Luxury Footwear Intelligence",
    page_icon="👠",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==========================================
# DARK MODE STYLING
# ==========================================

st.markdown("""
<style>

.stApp{
    background:#0B0C10;
    color:white;
}

section[data-testid="stSidebar"]{
    background:#111318;
    border-right:1px solid #252525;
}

.metric-card{
    background:#151A22;
    padding:20px;
    border-radius:18px;
    border:1px solid rgba(255,255,255,.08);
    text-align:center;
    box-shadow:0px 10px 30px rgba(0,0,0,.35);
}

.metric-card h2{
    color:#D4AF37;
}

.brand-card{
    background:#14171D;
    padding:22px;
    border-radius:18px;
    border:1px solid rgba(255,255,255,.08);
}

.dashboard-title{
    font-size:42px;
    font-weight:700;
    color:white;
}

.dashboard-subtitle{
    color:#B4B7BC;
    font-size:15px;
}

.stTabs [data-baseweb="tab"]{
    color:white;
}

.stTabs [aria-selected="true"]{
    background:#D4AF37;
    color:black;
}

</style>
""", unsafe_allow_html=True)

# ==========================================
# DATA
# ==========================================

brands_data = [
{
"Brand":"Christian Louboutin",
"Rev_2025_M":638.1,
"Footwear_Rev_M":510.5,
"Footwear_Share_Pct":80,
"Resale_Retention_Pct":70,
"Entry_Price_USD":795,
"Founded":1991,
"HQ":"Paris",
"CEO":"Alexis Mourot",
"Owner":"Independent / Exor",
"North_America_Pct":52,
"Europe_Pct":28,
"Asia_Pacific_Pct":20,
"Flagship":"So Kate 120",
"Story":"Inventor of the iconic red sole.",
"Strengths":"Prestige and strong resale value.",
"Weaknesses":"Steep heel pitch."
},
{
"Brand":"Saint Laurent",
"Rev_2025_M":2850,
"Footwear_Rev_M":513,
"Footwear_Share_Pct":18,
"Resale_Retention_Pct":65,
"Entry_Price_USD":795,
"Founded":1961,
"HQ":"Paris",
"CEO":"Cécile Cabanis",
"Owner":"Kering",
"North_America_Pct":28,
"Europe_Pct":35,
"Asia_Pacific_Pct":37,
"Flagship":"Opyum Heel",
"Story":"Global luxury fashion powerhouse.",
"Strengths":"Brand equity and scale.",
"Weaknesses":"Footwear is smaller part of business."
},
{
"Brand":"Jimmy Choo",
"Rev_2025_M":620,
"Footwear_Rev_M":527,
"Footwear_Share_Pct":85,
"Resale_Retention_Pct":58,
"Entry_Price_USD":695,
"Founded":1996,
"HQ":"London",
"CEO":"Hannah Colman",
"Owner":"Capri Holdings",
"North_America_Pct":40,
"Europe_Pct":35,
"Asia_Pacific_Pct":25,
"Flagship":"Romy",
"Story":"Red carpet and bridal footwear leader.",
"Strengths":"Wearability and bridal demand.",
"Weaknesses":"Premium materials wear quickly."
},
{
"Brand":"Manolo Blahnik",
"Rev_2025_M":123.5,
"Footwear_Rev_M":117.3,
"Footwear_Share_Pct":95,
"Resale_Retention_Pct":80,
"Entry_Price_USD":795,
"Founded":1970,
"HQ":"London",
"CEO":"Kristina Blahnik",
"Owner":"Family-Owned",
"North_America_Pct":38,
"Europe_Pct":42,
"Asia_Pacific_Pct":20,
"Flagship":"Hangisi",
"Story":"Artisanal luxury icon.",
"Strengths":"Highest craftsmanship and resale.",
"Weaknesses":"Smaller scale."
},
{
"Brand":"Gianvito Rossi",
"Rev_2025_M":100,
"Footwear_Rev_M":95,
"Footwear_Share_Pct":95,
"Resale_Retention_Pct":68,
"Entry_Price_USD":745,
"Founded":2006,
"HQ":"Milan",
"CEO":"Costanzo Ruocco",
"Owner":"Richemont",
"North_America_Pct":30,
"Europe_Pct":45,
"Asia_Pacific_Pct":25,
"Flagship":"Gianvito 105",
"Story":"Leader in quiet luxury.",
"Strengths":"Comfort and elegance.",
"Weaknesses":"Less recognisable globally."
}
]

df = pd.DataFrame(brands_data)

# ==========================================
# HEADER
# ==========================================

st.markdown("""
<div class='dashboard-title'>
👠 Luxury Footwear Executive Intelligence Platform
</div>

<div class='dashboard-subtitle'>
Financial Benchmarking • Market Intelligence • Competitive Analysis • Luxury Market Positioning
</div>
""", unsafe_allow_html=True)

st.divider()

# ==========================================
# SIDEBAR
# ==========================================

st.sidebar.header("Executive Controls")

selected_brands = st.sidebar.multiselect(
    "Brands",
    df["Brand"],
    default=df["Brand"]
)

minimum_revenue = st.sidebar.slider(
    "Minimum Revenue ($M)",
    0,
    3000,
    0
)

filtered_df = df[
    (df["Brand"].isin(selected_brands)) &
    (df["Rev_2025_M"] >= minimum_revenue)
]

# ==========================================
# KPI SECTION
# ==========================================

c1,c2,c3,c4 = st.columns(4)

with c1:
    st.markdown("""
    <div class='metric-card'>
        <h4>Revenue Leader</h4>
        <h2>$2.85B</h2>
        <p>Saint Laurent</p>
    </div>
    """, unsafe_allow_html=True)

with c2:
    st.markdown("""
    <div class='metric-card'>
        <h4>Top Shoe Brand</h4>
        <h2>$638M</h2>
        <p>Louboutin</p>
    </div>
    """, unsafe_allow_html=True)

with c3:
    st.markdown("""
    <div class='metric-card'>
        <h4>Best Resale</h4>
        <h2>80%</h2>
        <p>Manolo Blahnik</p>
    </div>
    """, unsafe_allow_html=True)

with c4:
    avg_price = filtered_df["Entry_Price_USD"].mean()
    st.markdown(f"""
    <div class='metric-card'>
        <h4>Average Price</h4>
        <h2>${avg_price:.0f}</h2>
        <p>Entry Luxury Heel</p>
    </div>
    """, unsafe_allow_html=True)

st.divider()

# ==========================================
# TABS
# ==========================================

tab1, tab2, tab3, tab4 = st.tabs([
    "Executive Overview",
    "Financial Analysis",
    "Competitive Intelligence",
    "Export"
])

# ==========================================
# TAB 1
# ==========================================

with tab1:

    st.subheader("Brand Intelligence")

    brand = st.selectbox(
        "Select Brand",
        filtered_df["Brand"]
    )

    row = filtered_df[
        filtered_df["Brand"] == brand
    ].iloc[0]

    left,right = st.columns([1,1])

    with left:

        st.metric(
            "2025 Revenue",
            f"${row['Rev_2025_M']:,.1f}M"
        )

        st.metric(
            "Footwear Revenue",
            f"${row['Footwear_Rev_M']:,.1f}M"
        )

        st.metric(
            "Resale Retention",
            f"{row['Resale_Retention_Pct']}%"
        )

    with right:

        st.write(f"**Owner:** {row['Owner']}")
        st.write(f"**CEO:** {row['CEO']}")
        st.write(f"**Founded:** {row['Founded']}")
        st.write(f"**HQ:** {row['HQ']}")
        st.write(f"**Flagship:** {row['Flagship']}")

    st.success(row["Strengths"])
    st.warning(row["Weaknesses"])

# ==========================================
# TAB 2
# ==========================================

with tab2:

    col1,col2 = st.columns(2)

    with col1:

        trend_data = filtered_df.melt(
            id_vars="Brand",
            value_vars=[
                "Rev_2025_M",
                "Footwear_Rev_M"
            ]
        )

        fig = px.bar(
            trend_data,
            x="Brand",
            y="value",
            color="variable",
            template="plotly_dark"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    with col2:

        fig2 = px.bar(
            filtered_df.sort_values(
                "Resale_Retention_Pct",
                ascending=False
            ),
            x="Brand",
            y="Resale_Retention_Pct",
            color="Brand",
            template="plotly_dark"
        )

        st.plotly_chart(
            fig2,
            use_container_width=True
        )

    st.subheader("2027 Scenario Simulator")

    growth = st.slider(
        "Revenue Growth %",
        -20,
        50,
        10
    )

    forecast = filtered_df.copy()

    forecast["Forecast_2027"] = (
        forecast["Rev_2025_M"]
        * (1 + growth/100)
    )

    fig3 = px.bar(
        forecast,
        x="Brand",
        y="Forecast_2027",
        color="Brand",
        template="plotly_dark"
    )

    st.plotly_chart(
        fig3,
        use_container_width=True
    )

# ==========================================
# TAB 3
# ==========================================

with tab3:

    st.subheader("Luxury Positioning Quadrant")

    fig = px.scatter(
        filtered_df,
        x="Rev_2025_M",
        y="Resale_Retention_Pct",
        size="Footwear_Rev_M",
        color="Brand",
        text="Brand",
        template="plotly_dark"
    )

    fig.add_vline(
        x=filtered_df["Rev_2025_M"].mean(),
        line_dash="dash"
    )

    fig.add_hline(
        y=filtered_df["Resale_Retention_Pct"].mean(),
        line_dash="dash"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.subheader("Radar Comparison")

    selected = st.multiselect(
        "Compare Brands",
        filtered_df["Brand"],
        default=filtered_df["Brand"][:2]
    )

    if len(selected) >= 2:

        radar_metrics = [
            "Rev_2025_M",
            "Footwear_Share_Pct",
            "Resale_Retention_Pct",
            "Entry_Price_USD"
        ]

        radar = go.Figure()

        for brand in selected:

            r = filtered_df[
                filtered_df["Brand"] == brand
            ].iloc[0]

            radar.add_trace(
                go.Scatterpolar(
                    r=[r[m] for m in radar_metrics],
                    theta=[
                        "Revenue",
                        "Footwear %",
                        "Resale",
                        "Entry Price"
                    ],
                    fill="toself",
                    name=brand
                )
            )

        radar.update_layout(
            template="plotly_dark"
        )

        st.plotly_chart(
            radar,
            use_container_width=True
        )

# ==========================================
# TAB 4
# ==========================================

with tab4:

    st.subheader("Dataset")

    st.dataframe(
        filtered_df,
        use_container_width=True
    )

    csv = filtered_df.to_csv(
        index=False
    ).encode()

    st.download_button(
        "📥 Download CSV",
        csv,
        "luxury_footwear_intelligence.csv",
        "text/csv"
    )

st.divider()

st.caption(
    "Luxury Footwear Executive Intelligence Platform | Dark Luxury Edition"
)
import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

# ==========================================
# PAGE CONFIG
# ==========================================

st.set_page_config(
    page_title="Luxury Footwear Intelligence",
    page_icon="👠",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==========================================
# DARK MODE STYLING
# ==========================================

st.markdown("""
<style>

.stApp{
    background:#0B0C10;
    color:white;
}

section[data-testid="stSidebar"]{
    background:#111318;
    border-right:1px solid #252525;
}

.metric-card{
    background:#151A22;
    padding:20px;
    border-radius:18px;
    border:1px solid rgba(255,255,255,.08);
    text-align:center;
    box-shadow:0px 10px 30px rgba(0,0,0,.35);
}

.metric-card h2{
    color:#D4AF37;
}

.brand-card{
    background:#14171D;
    padding:22px;
    border-radius:18px;
    border:1px solid rgba(255,255,255,.08);
}

.dashboard-title{
    font-size:42px;
    font-weight:700;
    color:white;
}

.dashboard-subtitle{
    color:#B4B7BC;
    font-size:15px;
}

.stTabs [data-baseweb="tab"]{
    color:white;
}

.stTabs [aria-selected="true"]{
    background:#D4AF37;
    color:black;
}

</style>
""", unsafe_allow_html=True)

# ==========================================
# DATA
# ==========================================

brands_data = [
{
"Brand":"Christian Louboutin",
"Rev_2025_M":638.1,
"Footwear_Rev_M":510.5,
"Footwear_Share_Pct":80,
"Resale_Retention_Pct":70,
"Entry_Price_USD":795,
"Founded":1991,
"HQ":"Paris",
"CEO":"Alexis Mourot",
"Owner":"Independent / Exor",
"North_America_Pct":52,
"Europe_Pct":28,
"Asia_Pacific_Pct":20,
"Flagship":"So Kate 120",
"Story":"Inventor of the iconic red sole.",
"Strengths":"Prestige and strong resale value.",
"Weaknesses":"Steep heel pitch."
},
{
"Brand":"Saint Laurent",
"Rev_2025_M":2850,
"Footwear_Rev_M":513,
"Footwear_Share_Pct":18,
"Resale_Retention_Pct":65,
"Entry_Price_USD":795,
"Founded":1961,
"HQ":"Paris",
"CEO":"Cécile Cabanis",
"Owner":"Kering",
"North_America_Pct":28,
"Europe_Pct":35,
"Asia_Pacific_Pct":37,
"Flagship":"Opyum Heel",
"Story":"Global luxury fashion powerhouse.",
"Strengths":"Brand equity and scale.",
"Weaknesses":"Footwear is smaller part of business."
},
{
"Brand":"Jimmy Choo",
"Rev_2025_M":620,
"Footwear_Rev_M":527,
"Footwear_Share_Pct":85,
"Resale_Retention_Pct":58,
"Entry_Price_USD":695,
"Founded":1996,
"HQ":"London",
"CEO":"Hannah Colman",
"Owner":"Capri Holdings",
"North_America_Pct":40,
"Europe_Pct":35,
"Asia_Pacific_Pct":25,
"Flagship":"Romy",
"Story":"Red carpet and bridal footwear leader.",
"Strengths":"Wearability and bridal demand.",
"Weaknesses":"Premium materials wear quickly."
},
{
"Brand":"Manolo Blahnik",
"Rev_2025_M":123.5,
"Footwear_Rev_M":117.3,
"Footwear_Share_Pct":95,
"Resale_Retention_Pct":80,
"Entry_Price_USD":795,
"Founded":1970,
"HQ":"London",
"CEO":"Kristina Blahnik",
"Owner":"Family-Owned",
"North_America_Pct":38,
"Europe_Pct":42,
"Asia_Pacific_Pct":20,
"Flagship":"Hangisi",
"Story":"Artisanal luxury icon.",
"Strengths":"Highest craftsmanship and resale.",
"Weaknesses":"Smaller scale."
},
{
"Brand":"Gianvito Rossi",
"Rev_2025_M":100,
"Footwear_Rev_M":95,
"Footwear_Share_Pct":95,
"Resale_Retention_Pct":68,
"Entry_Price_USD":745,
"Founded":2006,
"HQ":"Milan",
"CEO":"Costanzo Ruocco",
"Owner":"Richemont",
"North_America_Pct":30,
"Europe_Pct":45,
"Asia_Pacific_Pct":25,
"Flagship":"Gianvito 105",
"Story":"Leader in quiet luxury.",
"Strengths":"Comfort and elegance.",
"Weaknesses":"Less recognisable globally."
}
]

df = pd.DataFrame(brands_data)

# ==========================================
# HEADER
# ==========================================

st.markdown("""
<div class='dashboard-title'>
👠 Luxury Footwear Executive Intelligence Platform
</div>

<div class='dashboard-subtitle'>
Financial Benchmarking • Market Intelligence • Competitive Analysis • Luxury Market Positioning
</div>
""", unsafe_allow_html=True)

st.divider()

# ==========================================
# SIDEBAR
# ==========================================

st.sidebar.header("Executive Controls")

selected_brands = st.sidebar.multiselect(
    "Brands",
    df["Brand"],
    default=df["Brand"]
)

minimum_revenue = st.sidebar.slider(
    "Minimum Revenue ($M)",
    0,
    3000,
    0
)

filtered_df = df[
    (df["Brand"].isin(selected_brands)) &
    (df["Rev_2025_M"] >= minimum_revenue)
]

# ==========================================
# KPI SECTION
# ==========================================

c1,c2,c3,c4 = st.columns(4)

with c1:
    st.markdown("""
    <div class='metric-card'>
        <h4>Revenue Leader</h4>
        <h2>$2.85B</h2>
        <p>Saint Laurent</p>
    </div>
    """, unsafe_allow_html=True)

with c2:
    st.markdown("""
    <div class='metric-card'>
        <h4>Top Shoe Brand</h4>
        <h2>$638M</h2>
        <p>Louboutin</p>
    </div>
    """, unsafe_allow_html=True)

with c3:
    st.markdown("""
    <div class='metric-card'>
        <h4>Best Resale</h4>
        <h2>80%</h2>
        <p>Manolo Blahnik</p>
    </div>
    """, unsafe_allow_html=True)

with c4:
    avg_price = filtered_df["Entry_Price_USD"].mean()
    st.markdown(f"""
    <div class='metric-card'>
        <h4>Average Price</h4>
        <h2>${avg_price:.0f}</h2>
        <p>Entry Luxury Heel</p>
    </div>
    """, unsafe_allow_html=True)

st.divider()

# ==========================================
# TABS
# ==========================================

tab1, tab2, tab3, tab4 = st.tabs([
    "Executive Overview",
    "Financial Analysis",
    "Competitive Intelligence",
    "Export"
])

# ==========================================
# TAB 1
# ==========================================

with tab1:

    st.subheader("Brand Intelligence")

    brand = st.selectbox(
        "Select Brand",
        filtered_df["Brand"]
    )

    row = filtered_df[
        filtered_df["Brand"] == brand
    ].iloc[0]

    left,right = st.columns([1,1])

    with left:

        st.metric(
            "2025 Revenue",
            f"${row['Rev_2025_M']:,.1f}M"
        )

        st.metric(
            "Footwear Revenue",
            f"${row['Footwear_Rev_M']:,.1f}M"
        )

        st.metric(
            "Resale Retention",
            f"{row['Resale_Retention_Pct']}%"
        )

    with right:

        st.write(f"**Owner:** {row['Owner']}")
        st.write(f"**CEO:** {row['CEO']}")
        st.write(f"**Founded:** {row['Founded']}")
        st.write(f"**HQ:** {row['HQ']}")
        st.write(f"**Flagship:** {row['Flagship']}")

    st.success(row["Strengths"])
    st.warning(row["Weaknesses"])

# ==========================================
# TAB 2
# ==========================================

with tab2:

    col1,col2 = st.columns(2)

    with col1:

        trend_data = filtered_df.melt(
            id_vars="Brand",
            value_vars=[
                "Rev_2025_M",
                "Footwear_Rev_M"
            ]
        )

        fig = px.bar(
            trend_data,
            x="Brand",
            y="value",
            color="variable",
            template="plotly_dark"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    with col2:

        fig2 = px.bar(
            filtered_df.sort_values(
                "Resale_Retention_Pct",
                ascending=False
            ),
            x="Brand",
            y="Resale_Retention_Pct",
            color="Brand",
            template="plotly_dark"
        )

        st.plotly_chart(
            fig2,
            use_container_width=True
        )

    st.subheader("2027 Scenario Simulator")

    growth = st.slider(
        "Revenue Growth %",
        -20,
        50,
        10
    )

    forecast = filtered_df.copy()

    forecast["Forecast_2027"] = (
        forecast["Rev_2025_M"]
        * (1 + growth/100)
    )

    fig3 = px.bar(
        forecast,
        x="Brand",
        y="Forecast_2027",
        color="Brand",
        template="plotly_dark"
    )

    st.plotly_chart(
        fig3,
        use_container_width=True
    )

# ==========================================
# TAB 3
# ==========================================

with tab3:

