import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px

# 1. PAGE CONFIGURATION
st.set_page_config(
    page_title="EcoScale | Team 237 - SDG 12 & Eco-Literacy Intelligence",
    page_icon="🌍",
    layout="wide"
)

sdg_12_eco_literacy = "sdg12_eco_literacy_new.csv"

@st.cache_data
def load_data(path):
    df = pd.read_csv(path)
    df["secondary_gender_gap_f_minus_m"] = (
        df["combined total net enrolment rate, secondary, female"]
        - df["combined total net enrolment rate, secondary, male"]
    )
    return df

sdg_12_eco_literacy_df = load_data(sdg_12_eco_literacy)

# 2. EXACT COLUMN MAPPING FROM YOUR DATASET
COL_LAYS = "learning-adjusted years of school"
COL_NO_EDU = "share of population with no formal education, 1820-2020"
COL_SOME_EDU = "share of population with some formal education, 1820-2020"
COL_PRIM_F = "combined total net enrolment rate, primary, female"
COL_SEC_F = "combined total net enrolment rate, secondary, female"
COL_GENDER_GAP = "secondary_gender_gap_f_minus_m"

# 3. HEADER & TEAM BANNER
st.title("🌍 EcoScale: Expanding Production in the Face of Environmental Responsibility")
st.markdown(
    "**10Alytics Global Hackathon 2026 | SDG 12: Responsible Consumption & Production**  \n"
    "*Proving how educational quality and public eco-literacy serve as the essential guardrail for sustainable industrial growth.*"
)
st.caption(
    "👥 **Team 237:** Iliyas Muhammad (Web Developer) • Emmanuel Nneji (Software Developer) • Grace Eneh Ogwuche (Data Analyst)"
)
st.divider()

# 4. SIDEBAR: FILTERS, COUNTRY SPOTLIGHT & TEAM CREDITS
st.sidebar.header("🔎 Filter & Country Spotlight")
all_quadrants = sorted(sdg_12_eco_literacy_df["Theme_Quadrant"].dropna().unique())
selected_quadrants = st.sidebar.multiselect(
    "Eco-Responsibility Quadrant:",
    options=all_quadrants,
    default=all_quadrants
)

filtered_sdg_12_eco_literacy_df = sdg_12_eco_literacy_df[
    sdg_12_eco_literacy_df["Theme_Quadrant"].isin(selected_quadrants)
].copy()

country_list = sorted(sdg_12_eco_literacy_df["country"].dropna().unique())
default_idx = country_list.index("Nigeria") if "Nigeria" in country_list else 0
selected_country = st.sidebar.selectbox("Spotlight Country:", country_list, index=default_idx)

c_row = sdg_12_eco_literacy_df[sdg_12_eco_literacy_df["country"] == selected_country].iloc[0]

st.sidebar.markdown("---")
st.sidebar.subheader(f"📍 {selected_country} Benchmark")
st.sidebar.info(f"**Quadrant:** {c_row['Theme_Quadrant']}")
st.sidebar.metric("Production Growth (2010+)", f"{c_row['production_growth_pct']:.1f}%")
st.sidebar.metric("Inadequately Managed Plastic", f"{c_row['plastic_inadequately_managed_pct_2010']:.1f}%")
st.sidebar.metric("Learning-Adjusted Schooling", f"{c_row[COL_LAYS]:.2f} yrs")
st.sidebar.metric("Air Pollution (PM2.5)", f"{c_row['pm25_ug_m3']:.1f} µg/m³")
st.sidebar.metric("Flood Affected (2010+)", f"{int(c_row['flood_total_affected']):,}")

st.sidebar.markdown("---")
st.sidebar.markdown(
    "### 👥 Team 237\n"
    "- **Iliyas Muhammad** — *Web Developer*\n"
    "- **Emmanuel Nneji** — *Software Developer*\n"
    "- **Grace Eneh Ogwuche** — *Data Analyst*"
)

# 5. TOP KPI SUMMARY CARDS
unchecked = sdg_12_eco_literacy_df[sdg_12_eco_literacy_df["Theme_Quadrant"].str.startswith("1.")]
responsible = sdg_12_eco_literacy_df[sdg_12_eco_literacy_df["Theme_Quadrant"].str.startswith("2.")]

k1, k2, k3, k4 = st.columns(4)
with k1:
    diff_waste = (
        unchecked["plastic_inadequately_managed_pct_2010"].mean()
        - responsible["plastic_inadequately_managed_pct_2010"].mean()
    )
    st.metric(
        "Unchecked Expansion Waste Avg",
        f"{unchecked['plastic_inadequately_managed_pct_2010'].mean():.1f}%",
        delta=f"+{diff_waste:.1f}% vs Responsible Expansion",
        delta_color="inverse"
    )
with k2:
    st.metric(
        "Responsible Expansion Waste Avg",
        f"{responsible['plastic_inadequately_managed_pct_2010'].mean():.1f}%",
        delta="High Growth + High Eco-Literacy",
        delta_color="normal"
    )
with k3:
    st.metric(
        "Avg Air Pollution PM2.5 (Filtered)",
        f"{filtered_sdg_12_eco_literacy_df['pm25_ug_m3'].mean():.1f} µg/m³"
    )
with k4:
    st.metric(
        "Total Flood Victims (Filtered)",
        f"{int(filtered_sdg_12_eco_literacy_df['flood_total_affected'].sum()):,}"
    )

# 6. THREE INTERACTIVE PILLAR TABS
tab1, tab2, tab3 = st.tabs([
    "📊 Pillar 1: Global Production & Waste Map",
    "🧪 Pillar 2: Education vs. Pollution & Floods",
    "🎛️ Pillar 3: SDG 12 Eco-Literacy Simulator"
])

# === TAB 1: GLOBAL MAP & QUADRANT COMPARISON ===
with tab1:
    st.subheader("Global Distribution of Inadequately Managed Plastic Waste (%)")
    fig_map = px.choropleth(
        filtered_sdg_12_eco_literacy_df,
        locations="iso_code",
        color="plastic_inadequately_managed_pct_2010",
        hover_name="country",
        hover_data={
            "Theme_Quadrant": True,
            "production_growth_pct": ":.1f",
            COL_LAYS: ":.2f",
            "pm25_ug_m3": ":.1f",
            "flood_total_affected": ":,"
        },
        color_continuous_scale="YlOrRd",
        labels={
            "plastic_inadequately_managed_pct_2010": "Mismanaged Plastic (%)",
            COL_LAYS: "Learning-Adj. Schooling (Yrs)"
        }
    )
    fig_map.update_layout(margin=dict(l=0, r=0, t=10, b=0), height=430)
    st.plotly_chart(fig_map, use_container_width=True)

    st.subheader("Expanding Production vs. Environmental Responsibility Across the 4 Quadrants")
    if filtered_sdg_12_eco_literacy_df.empty:
        st.warning("Please select at least one Eco-Responsibility Quadrant in the sidebar.")
    else:
        quad_df = filtered_sdg_12_eco_literacy_df.groupby("Theme_Quadrant", as_index=False).agg({
            "plastic_inadequately_managed_pct_2010": "mean",
            "pm25_ug_m3": "mean",
            "flood_affected_per_100k": "mean",
            COL_LAYS: "mean"
        }).round(2)

    col_a, col_b = st.columns(2)
    with col_a:
        fig_b1 = px.bar(
            quad_df,
            x="Theme_Quadrant",
            y="plastic_inadequately_managed_pct_2010",
            color="Theme_Quadrant",
            text_auto=".1f",
            title="Average Mismanaged Plastic (%) by Quadrant",
            labels={"plastic_inadequately_managed_pct_2010": "Mismanaged Plastic (%)", "Theme_Quadrant": ""}
        )
        fig_b1.update_layout(showlegend=False)
        st.plotly_chart(fig_b1, use_container_width=True)

    with col_b:
        fig_b2 = px.bar(
            quad_df,
            x="Theme_Quadrant",
            y="flood_affected_per_100k",
            color="Theme_Quadrant",
            text_auto=".0f",
            title="Average Flood Affected per 100k Population by Quadrant",
            labels={"flood_affected_per_100k": "Flood Affected / 100k", "Theme_Quadrant": ""}
        )
        fig_b2.update_layout(showlegend=False)
        st.plotly_chart(fig_b2, use_container_width=True)

# === TAB 2: OFFICIAL EDUCATION METRICS VS ENVIRONMENTAL HARM ===
with tab2:
    st.subheader("Empirical Proof: Education Quality & Inclusion vs. Environmental Harm")

    edu_map = {
        "Learning-Adjusted Years of Schooling (Quality)": COL_LAYS,
        "Share of Population with No Formal Education (%)": COL_NO_EDU,
        "Female Secondary Net Enrolment Rate (%)": COL_SEC_F,
        "Female Primary Net Enrolment Rate (%)": COL_PRIM_F,
        "Secondary Gender Enrolment Gap (Female - Male %)": COL_GENDER_GAP
    }

    env_map = {
        "Inadequately Managed Plastic Waste (%)": "plastic_inadequately_managed_pct_2010",
        "Mismanaged Plastic per Person (kg/year)": "mismanaged_plastic_kg_per_person_year",
        "Air Pollution PM2.5 (µg/m³)": "pm25_ug_m3",
        "Flood Disaster Impact (Log Victims)": "log_flood_affected",
        "Flood Victims per 100k Population": "flood_affected_per_100k"
    }

    sc1, sc2 = st.columns(2)
    with sc1:
        x_label = st.selectbox("Select Official Education Metric (X-Axis):", list(edu_map.keys()))
    with sc2:
        y_label = st.selectbox("Select Environmental / Disaster Impact (Y-Axis):", list(env_map.keys()))

    fig_scatter = px.scatter(
        filtered_sdg_12_eco_literacy_df,
        x=edu_map[x_label],
        y=env_map[y_label],
        color="Theme_Quadrant",
        size="population",
        hover_name="country",
        trendline="ols",
        labels={edu_map[x_label]: x_label, env_map[y_label]: y_label},
        title=f"{x_label} vs. {y_label}"
    )
    st.plotly_chart(fig_scatter, use_container_width=True)

# === TAB 3: INTERACTIVE SDG 12 & ECO-LITERACY SIMULATOR ===
with tab3:
    st.subheader(f"🎛️ SDG 12 Policy & Eco-Literacy Simulator: {selected_country}")
    st.write(
        "Adjust the policy levers below to project how scaling **Public Eco-Literacy**, "
        "**School Environmental Curriculum**, and **Extended Producer Responsibility (EPR)** "
        "curbs mismanaged plastic waste and drainage-induced flood exposure."
    )

    s_left, s_right = st.columns([1, 1.3])

    with s_left:
        eco_reach = st.slider("Community Eco-Literacy & Waste Sorting Campaigns (%)", 0, 100, 40)
        curriculum_boost = st.slider("School Sustainability & Climate Literacy Boost (%)", 0, 100, 30)
        epr_policy = st.slider("Producer Packaging Accountability / EPR Compliance (%)", 0, 100, 25)

    base_waste_pct = float(c_row["plastic_inadequately_managed_pct_2010"])
    base_waste_tonnes = float(c_row["mismanaged_plastic_tonnes"])
    base_flood_100k = float(c_row["flood_affected_per_100k"])

    reduction_pct = min(
        0.75,
        (eco_reach * 0.0032) + (curriculum_boost * 0.0028) + (epr_policy * 0.0030)
    )

    new_waste_pct = base_waste_pct * (1 - reduction_pct)
    diverted_tonnes = base_waste_tonnes * reduction_pct
    new_flood_100k = base_flood_100k * (1 - (reduction_pct * 0.40))

    with s_right:
        m1, m2, m3 = st.columns(3)
        m1.metric(
            "Projected Mismanaged Plastic",
            f"{new_waste_pct:.1f}%",
            delta=f"-{(base_waste_pct - new_waste_pct):.1f}%",
            delta_color="normal"
        )
        m2.metric(
            "Plastic Diverted Annually",
            f"{diverted_tonnes:,.0f} t",
            delta=f"-{reduction_pct*100:.0f}% total waste"
        )
        m3.metric(
            "Projected Flood Exposure / 100k",
            f"{new_flood_100k:,.1f}",
            delta=f"-{(base_flood_100k - new_flood_100k):,.1f}",
            delta_color="normal"
        )

        comp_df = pd.DataFrame({
            "Scenario": ["Current Baseline", "With EcoScale Intervention"],
            "Inadequately Managed Plastic (%)": [base_waste_pct, new_waste_pct]
        })
        fig_sim = px.bar(
            comp_df,
            x="Scenario",
            y="Inadequately Managed Plastic (%)",
            color="Scenario",
            text_auto=".1f",
            title=f"{selected_country}: Mismanaged Plastic Reduction Forecast"
        )
        fig_sim.update_layout(showlegend=False, height=300)
        st.plotly_chart(fig_sim, use_container_width=True)
