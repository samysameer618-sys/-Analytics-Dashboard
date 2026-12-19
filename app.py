import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px

st.set_page_config(
    page_title="Hotel Booking Dashboard",
    page_icon="🏨",
    layout="wide",
    initial_sidebar_state="expanded",
)

df = pd.read_csv("hotels (1).csv")
df.columns = df.columns.str.strip()

# Presentation layer: consistent spacing, readable cards, and responsive chart sizing.
st.markdown(
    """
    <style>
        .block-container {
            max-width: 100%;
            padding-top: 1.25rem;
            padding-bottom: 3rem;
            padding-left: clamp(1rem, 2vw, 2rem);
            padding-right: clamp(1rem, 2vw, 2rem);
        }
        [data-testid="stSidebar"] {
            min-width: 250px;
            max-width: 280px;
        }
        [data-testid="stMetric"] {
            background: var(--secondary-background-color);
            border: 1px solid rgba(128, 128, 128, 0.18);
            border-radius: 14px;
            padding: 18px 20px;
            min-height: 112px;
        }
        [data-testid="stMetricLabel"] {
            font-size: 0.9rem;
        }
        [data-testid="stMetricValue"] {
            font-size: clamp(1.45rem, 2vw, 2rem);
        }
        h1 {
            margin-bottom: 1.35rem;
            letter-spacing: -0.025em;
        }
        h2, h3 {
            margin-top: 1.2rem;
            margin-bottom: 0.8rem;
        }
        div[data-testid="stVerticalBlock"] > div:has(> [data-testid="stHorizontalBlock"]) {
            gap: 1.25rem;
        }
        .stPlotlyChart, [data-testid="stImage"] {
            border-radius: 12px;
        }
        div[data-testid="stDownloadButton"] button {
            min-height: 44px;
            padding-left: 1.25rem;
            padding-right: 1.25rem;
        }
        @media (max-width: 900px) {
            .block-container {
                padding-left: 1rem;
                padding-right: 1rem;
                padding-top: 1.25rem;
            }
        }
    </style>
    """,
    unsafe_allow_html=True,
)

st.sidebar.image("12.png", width=100)
st.sidebar.title("Hotel Dashboard Filters")

years = sorted(df["arrival_date_year"].dropna().unique())
months = df["arrival_date_month"].dropna().unique()

selected_year = st.sidebar.selectbox("Select Year", years)
selected_month = st.sidebar.selectbox("Select Month", months)

filtered_df = df[
    (df["arrival_date_year"] == selected_year)
    & (df["arrival_date_month"] == selected_month)
]

st.title("🏨 Hotel Booking Dashboard")

metric_cols = st.columns(4, gap="large")
metric_cols[0].metric("Total Bookings", f"{filtered_df.shape[0]:,}")
metric_cols[1].metric("Countries", f"{filtered_df['country'].nunique():,}")
metric_cols[2].metric("Avg. ADR", f"${filtered_df['adr'].mean():,.2f}")
metric_cols[3].metric(
    "Max Special Requests",
    f"{filtered_df['total_of_special_requests'].max():,}",
)

# Keep the three requested charts aligned to the same visual width.
adr_col, _ = st.columns([0.65, 0.35], gap="large")
with adr_col:
    st.subheader("💰 Average ADR per Country")
    avg_adr = (
        filtered_df.groupby("country")["adr"]
        .mean()
        .sort_values(ascending=False)
        .head(10)
    )
    fig1, ax1 = plt.subplots(figsize=(6, 3.6), dpi=100, constrained_layout=True)
    avg_adr.plot(kind="bar", ax=ax1, color="skyblue", width=0.72)
    ax1.set_ylabel("Average ADR ($)")
    ax1.tick_params(axis="x", labelrotation=38, labelsize=8)
    ax1.tick_params(axis="y", labelsize=8)
    ax1.grid(axis="y", alpha=0.2)
    ax1.set_axisbelow(True)
    st.pyplot(fig1, use_container_width=True)
    plt.close(fig1)

share_col, _ = st.columns([0.65, 0.35], gap="large")
with share_col:
    st.subheader("📊 Market Segment Share")
    market_counts = filtered_df["market_segment"].value_counts()
    online_ta_count = market_counts.get("Online TA", 0)
    other_count = market_counts.sum() - online_ta_count
    simplified_counts = pd.Series(
        {"Online TA": online_ta_count, "Other": other_count}
    )
    fig2, ax2 = plt.subplots(figsize=(6, 3.6), dpi=100, constrained_layout=True)
    ax2.pie(
        simplified_counts,
        labels=simplified_counts.index,
        autopct="%1.1f%%",
        startangle=140,
        colors=["#1f77b4", "#ff7f0e"],
        textprops={"fontsize": 9},
        wedgeprops={"width": 0.62, "edgecolor": "white", "linewidth": 2},
    )
    ax2.axis("equal")
    st.pyplot(fig2, use_container_width=True)
    plt.close(fig2)

st.divider()

# Full-width trend chart avoids cramped month labels.
with st.container():
    st.subheader("📈 Monthly Booking Trend")
    month_order = [
        "January", "February", "March", "April", "May", "June",
        "July", "August", "September", "October", "November", "December",
    ]
    month_to_number = {month: i + 1 for i, month in enumerate(month_order)}
    df["month_num"] = df["arrival_date_month"].map(month_to_number)
    monthly_trend = (
        df.groupby(["arrival_date_year", "month_num"])
        .size()
        .reset_index(name="Bookings")
    )
    fig3, ax3 = plt.subplots(figsize=(8, 4.8), constrained_layout=True)
    for year in monthly_trend["arrival_date_year"].unique():
        subset = monthly_trend[monthly_trend["arrival_date_year"] == year]
        ax3.plot(
            subset["month_num"],
            subset["Bookings"],
            marker="o",
            markersize=4,
            linewidth=2,
            label=str(year),
        )
    ax3.set_xticks(range(1, 13))
    ax3.set_xticklabels(
        [month[:3] for month in month_order],
        rotation=0,
    )
    ax3.set_ylabel("Bookings")
    ax3.set_xlabel("Month")
    ax3.grid(alpha=0.2)
    ax3.legend(title="Year", frameon=False, ncol=2)
    st.pyplot(fig3, use_container_width=True)
    plt.close(fig3)

st.divider()

with st.container():
    st.subheader("🌍 ADR Bubble Map by Country")
    if "country" in df.columns:
        adr_by_country = (
            filtered_df.groupby("country")["adr"]
            .mean()
            .reset_index()
        )
        fig_map = px.scatter_geo(
            adr_by_country,
            locations="country",
            locationmode="ISO-3",
            color="adr",
            size="adr",
            projection="natural earth",
            title="Average ADR per Country",
            color_continuous_scale="Plasma",
            height=520,
        )
        fig_map.update_traces(marker_line_width=0)
        fig_map.update_layout(
            autosize=True,
            margin=dict(l=12, r=12, t=48, b=12),
            title_x=0.5,
            coloraxis_colorbar=dict(title="ADR ($)"),
        )
        st.plotly_chart(fig_map, use_container_width=True)

st.divider()

st.subheader("🔗 Correlation Heatmap")
numeric_df = filtered_df.select_dtypes(include=["float64", "int64"])
st.sidebar.subheader("🔧 Correlation Heatmap Settings")
selected_corr_cols = st.sidebar.multiselect(
    "Select Numeric Columns for Correlation",
    options=numeric_df.columns.tolist(),
    default=numeric_df.columns.tolist(),
)

if selected_corr_cols:
    corr_matrix = numeric_df[selected_corr_cols].corr()
    heatmap_width = max(5, min(6, len(selected_corr_cols) * 0.42))
    fig_corr, ax_corr = plt.subplots(
        figsize=(6, 4.5),
        dpi=100,
        constrained_layout=True,
    )
    sns.heatmap(
        corr_matrix,
        annot=True,
        fmt=".2f",
        cmap="coolwarm",
        ax=ax_corr,
        annot_kws={"size": 6},
        linewidths=0.4,
        linecolor="white",
        cbar_kws={"shrink": 0.8},
    )
    ax_corr.tick_params(axis="x", labelrotation=35, labelsize=6)
    ax_corr.tick_params(axis="y", labelrotation=0, labelsize=6)
    st.pyplot(fig_corr, use_container_width=True)
    plt.close(fig_corr)
else:
    st.info("Please select at least one column to display the correlation heatmap.")

st.divider()

st.subheader("⬇️ Download Filtered Data")
csv = filtered_df.to_csv(index=False).encode("utf-8")
st.download_button(
    "Download CSV",
    csv,
    "filtered_data.csv",
    "text/csv",
    use_container_width=False,
)
