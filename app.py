
import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from pathlib import Path

st.set_page_config(page_title="SkyCity | Channel Analytics", page_icon="🍽️", layout="wide")
st.markdown("""
<style>
.block-container {padding-top: 1.4rem; padding-bottom: 2rem;}
[data-testid="stMetric"] {background: #f5f7fb; padding: 14px 16px; border-radius: 12px;}
.small-note {color:#64748b;font-size:0.88rem}
</style>
""", unsafe_allow_html=True)

CHANNELS = {
    "In-Store": "InStoreOrders",
    "Uber Eats": "UberEatsOrders",
    "DoorDash": "DoorDashOrders",
    "Self-Delivery": "SelfDeliveryOrders",
}
REVENUE = {
    "In-Store": "InStoreRevenue",
    "Uber Eats": "UberEatsRevenue",
    "DoorDash": "DoorDashRevenue",
    "Self-Delivery": "SelfDeliveryRevenue",
}
PROFIT = {
    "In-Store": "InStoreNetProfit",
    "Uber Eats": "UberEatsNetProfit",
    "DoorDash": "DoorDashNetProfit",
    "Self-Delivery": "SelfDeliveryNetProfit",
}

@st.cache_data
def load_data():
    candidates = [
        Path(__file__).parent / "data" / "skycity_restaurants.csv",
        Path(__file__).parent.parent / "data" / "skycity_restaurants.csv",
        Path("data/skycity_restaurants.csv"),
    ]
    for p in candidates:
        if p.exists():
            data = pd.read_csv(p)
            break
    else:
        st.error("Dataset not found. Keep data/skycity_restaurants.csv in the project folder.")
        st.stop()
    order_cols = list(CHANNELS.values())
    data["CalculatedOrders"] = data[order_cols].sum(axis=1)
    data["OrderCountCheck"] = data["CalculatedOrders"] == data["MonthlyOrders"]
    data["InStoreActualShare"] = data["InStoreOrders"] / data["CalculatedOrders"].replace(0, np.nan)
    data["UberEatsActualShare"] = data["UberEatsOrders"] / data["CalculatedOrders"].replace(0, np.nan)
    data["DoorDashActualShare"] = data["DoorDashOrders"] / data["CalculatedOrders"].replace(0, np.nan)
    data["SelfDeliveryActualShare"] = data["SelfDeliveryOrders"] / data["CalculatedOrders"].replace(0, np.nan)
    delivery = data[["UberEatsOrders","DoorDashOrders","SelfDeliveryOrders"]].sum(axis=1)
    data["AggregatorDeliveryShare"] = (
        data["UberEatsOrders"] + data["DoorDashOrders"]
    ) / delivery.replace(0, np.nan)
    data["MaxAggregatorDeliveryShare"] = data[["UberEatsOrders","DoorDashOrders"]].max(axis=1) / delivery.replace(0, np.nan)
    # HHI-based diversification score: 0 = concentrated, 100 = evenly distributed across four channels.
    share_cols = ["InStoreActualShare","UberEatsActualShare","DoorDashActualShare","SelfDeliveryActualShare"]
    hhi = (data[share_cols] ** 2).sum(axis=1)
    min_hhi, max_hhi = 0.25, 1.0
    data["DiversificationScore"] = ((max_hhi - hhi) / (max_hhi - min_hhi) * 100).clip(0,100)
    data["DependencyRisk"] = np.select(
        [data["MaxAggregatorDeliveryShare"] >= .70,
         data["AggregatorDeliveryShare"] >= .70],
        ["High: single aggregator ≥70%", "Elevated: aggregators ≥70% of delivery"],
        default="Balanced: no threshold breach"
    )
    return data

df = load_data()
st.title("🍽️ SkyCity Auckland | Multi-Channel Analytics")
st.caption("Restaurant ordering-channel performance, geographic patterns and dependency risk")
st.info("Analytical note: channel market shares shown here are recalculated from order counts using a common denominator. The supplied UE/DD/SD share fields describe the delivery-channel mix, not total-order market share.")

with st.sidebar:
    st.header("Dashboard filters")
    regions = sorted(df["Subregion"].dropna().unique())
    cuisines = sorted(df["CuisineType"].dropna().unique())
    segments = sorted(df["Segment"].dropna().unique())
    selected_regions = st.multiselect("Subregion", regions, default=regions)
    selected_cuisines = st.multiselect("Cuisine", cuisines, default=cuisines)
    selected_segments = st.multiselect("Restaurant segment", segments, default=segments)
    channel_view = st.radio("Channel view", ["All channels", "In-Store vs Delivery"], horizontal=False)
    st.divider()
    st.caption("Filters apply to all dashboard sections.")

f = df[
    df["Subregion"].isin(selected_regions)
    & df["CuisineType"].isin(selected_cuisines)
    & df["Segment"].isin(selected_segments)
].copy()
if f.empty:
    st.warning("No records match the selected filters.")
    st.stop()

order_cols = list(CHANNELS.values())
total_orders = int(f[order_cols].sum().sum())
revenue_total = float(f[list(REVENUE.values())].sum().sum())
profit_total = float(f[list(PROFIT.values())].sum().sum())
agg_orders = int(f[["UberEatsOrders","DoorDashOrders"]].sum().sum())
agg_share = agg_orders / total_orders if total_orders else 0
instore_share = float(f["InStoreOrders"].sum() / total_orders) if total_orders else 0

m1,m2,m3,m4,m5 = st.columns(5)
m1.metric("Restaurants", f"{len(f):,}")
m2.metric("Total monthly orders", f"{total_orders:,}")
m3.metric("Aggregator order share", f"{agg_share:.1%}")
m4.metric("Total channel revenue", f"${revenue_total:,.0f}")
m5.metric("Combined net profit", f"${profit_total:,.0f}")

tab1,tab2,tab3,tab4,tab5 = st.tabs([
    "Overview", "Geography", "Cuisine & Segment", "Dependency Risk", "Data Quality"
])

with tab1:
    st.subheader("Channel mix overview")
    if channel_view == "All channels":
        vals = f[order_cols].sum()
        labels = list(CHANNELS.keys())
    else:
        vals = pd.Series({
            "In-Store": f["InStoreOrders"].sum(),
            "Delivery": f[["UberEatsOrders","DoorDashOrders","SelfDeliveryOrders"]].sum().sum()
        })
        labels = vals.index.tolist()
    c1,c2 = st.columns([1.1,1])
    with c1:
        fig = px.pie(names=labels, values=vals.values, hole=.55,
                     title="Share of all orders", color_discrete_sequence=px.colors.qualitative.Set2)
        fig.update_traces(textposition="inside", textinfo="label+percent")
        st.plotly_chart(fig, use_container_width=True)
    with c2:
        channel_summary = pd.DataFrame({
            "Channel": list(CHANNELS.keys()),
            "Orders": [int(f[c].sum()) for c in CHANNELS.values()],
            "Revenue": [float(f[REVENUE[k]].sum()) for k in CHANNELS],
            "Net profit": [float(f[PROFIT[k]].sum()) for k in CHANNELS],
        })
        channel_summary["Order share"] = channel_summary["Orders"] / channel_summary["Orders"].sum()
        st.dataframe(channel_summary.style.format({
            "Orders":"{:,.0f}", "Revenue":"${:,.0f}", "Net profit":"${:,.0f}", "Order share":"{:.1%}"
        }), use_container_width=True, hide_index=True)
    st.subheader("Channel order contribution")
    long = f.melt(id_vars=["RestaurantID"], value_vars=order_cols, var_name="Channel", value_name="Orders")
    long["Channel"] = long["Channel"].map({v:k for k,v in CHANNELS.items()})
    by_channel = long.groupby("Channel", as_index=False)["Orders"].sum().sort_values("Orders", ascending=False)
    fig = px.bar(by_channel, x="Channel", y="Orders", text_auto=".2s", title="Total orders by channel")
    st.plotly_chart(fig, use_container_width=True)

with tab2:
    st.subheader("Subregion-wise channel preference")
    reg = f.groupby("Subregion")[order_cols].sum().reset_index()
    reg_long = reg.melt(id_vars="Subregion", var_name="Channel", value_name="Orders")
    reg_long["Channel"] = reg_long["Channel"].map({v:k for k,v in CHANNELS.items()})
    reg_long["Share"] = reg_long.groupby("Subregion")["Orders"].transform(lambda x: x/x.sum())
    fig = px.density_heatmap(reg_long, x="Channel", y="Subregion", z="Share",
                             histfunc="avg", text_auto=".1%", title="Channel share heatmap by subregion",
                             color_continuous_scale="Blues")
    st.plotly_chart(fig, use_container_width=True)
    fig = px.bar(reg_long, x="Subregion", y="Share", color="Channel", barmode="stack",
                 title="Channel mix by subregion", text_auto=".0%")
    st.plotly_chart(fig, use_container_width=True)

with tab3:
    st.subheader("Cuisine and business-segment patterns")
    dimension = st.radio("Compare by", ["CuisineType","Segment"], horizontal=True)
    grouped = f.groupby(dimension)[order_cols].sum().reset_index()
    g_long = grouped.melt(id_vars=dimension, var_name="Channel", value_name="Orders")
    g_long["Channel"] = g_long["Channel"].map({v:k for k,v in CHANNELS.items()})
    g_long["Share"] = g_long.groupby(dimension)["Orders"].transform(lambda x:x/x.sum())
    fig = px.bar(g_long, x=dimension, y="Share", color="Channel", barmode="stack",
                 title=f"Channel distribution by {dimension}", text_auto=".0%")
    st.plotly_chart(fig, use_container_width=True)
    st.dataframe(grouped, use_container_width=True, hide_index=True)

with tab4:
    st.subheader("Channel dependency and diversification")
    st.caption("A single-aggregator high-risk flag is based on one aggregator representing at least 70% of delivery orders. An elevated flag identifies combined aggregator share of at least 70% of delivery orders.")
    risk_counts = f["DependencyRisk"].value_counts().rename_axis("Risk category").reset_index(name="Restaurants")
    c1,c2 = st.columns(2)
    with c1:
        fig = px.bar(risk_counts, x="Risk category", y="Restaurants", color="Risk category",
                     title="Restaurant risk profile")
        st.plotly_chart(fig, use_container_width=True)
    with c2:
        fig = px.histogram(f, x="DiversificationScore", nbins=20,
                           title="Distribution of channel diversification score")
        st.plotly_chart(fig, use_container_width=True)
    st.metric("Average diversification score", f"{f['DiversificationScore'].mean():.1f}/100")
    risk_table = f[["RestaurantID","RestaurantName","Subregion","CuisineType","Segment",
                    "AggregatorDeliveryShare","MaxAggregatorDeliveryShare","DiversificationScore","DependencyRisk"]].copy()
    risk_table = risk_table.sort_values(["MaxAggregatorDeliveryShare","AggregatorDeliveryShare"], ascending=False)
    st.dataframe(risk_table.style.format({
        "AggregatorDeliveryShare":"{:.1%}","MaxAggregatorDeliveryShare":"{:.1%}",
        "DiversificationScore":"{:.1f}"
    }), use_container_width=True, hide_index=True)
    st.download_button("Download filtered risk table (CSV)", risk_table.to_csv(index=False).encode("utf-8"),
                       "restaurant_dependency_risk.csv", "text/csv")

with tab5:
    st.subheader("Data validation and transparency")
    checks = pd.DataFrame([
        ["Channel orders sum to MonthlyOrders", int((df["OrderCountCheck"]).sum()), len(df),
         "PASS" if df["OrderCountCheck"].all() else "REVIEW"],
        ["Missing values across dataset", int(df.isna().sum().sum()), 0,
         "PASS" if df.isna().sum().sum()==0 else "REVIEW"],
        ["Duplicate RestaurantID", int(df["RestaurantID"].duplicated().sum()), 0,
         "PASS" if not df["RestaurantID"].duplicated().any() else "REVIEW"],
        ["UE + DD + SD delivery shares sum to 100%", int(((df["UE_share"]+df["DD_share"]+df["SD_share"]-1).abs()<1e-8).sum()), len(df),
         "PASS" if np.allclose(df["UE_share"]+df["DD_share"]+df["SD_share"],1) else "REVIEW"],
    ], columns=["Validation check","Observed","Expected","Status"])
    st.dataframe(checks, use_container_width=True, hide_index=True)
    st.warning("The four supplied share columns do not sum to 100% together because InStoreShare uses total orders while UE_share, DD_share and SD_share describe the delivery mix. Use the calculated order-count shares for cross-channel comparisons.")
    st.write("MonthlyOrders reconciliation difference distribution")
    diff = df["CalculatedOrders"] - df["MonthlyOrders"]
    st.write(diff.describe().to_frame("Difference"))
    st.write("Numeric field summary")
    st.dataframe(f.select_dtypes(include=np.number).describe().T, use_container_width=True)

st.divider()
st.caption("SkyCity Auckland | Unified Mentor analytics project | Figures are descriptive of the supplied dataset and do not establish causation.")
