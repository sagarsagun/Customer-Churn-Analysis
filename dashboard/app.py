from pathlib import Path
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

st.set_page_config(page_title="Telco Customer Churn Dashboard", layout="wide")

DATA_DIR = Path(__file__).resolve().parent / "data"
COLOR_CHURN = "#E76F51"
COLOR_RETAINED = "#2A9D8F"
COLOR_DARK = "#264653"

TENURE_ORDER = ["0-12", "13-24", "25-48", "49-72"]
CONTRACT_ORDER = ["Month-to-month", "One year", "Two year"]
SEGMENT_ORDER = [
    "New month-to-month",
    "Established month-to-month",
    "One-year contract",
    "Two-year contract",
]
RISK_BAND_ORDER = ["High", "Medium", "Low"]


@st.cache_data
def load_data():
    customers = pd.read_csv(DATA_DIR / "customers.csv")
    segment_summary = pd.read_csv(DATA_DIR / "segment_summary.csv")
    gains_table = pd.read_csv(DATA_DIR / "gains_table.csv")
    model_metrics = pd.read_csv(DATA_DIR / "model_metrics.csv")
    return customers, segment_summary, gains_table, model_metrics


customers, segment_summary, gains_table, model_metrics = load_data()

st.sidebar.title("Navigation")
page = st.sidebar.radio(
    "Select Page",
    ["Executive Overview", "Customer Analysis", "Retention Strategy"],
)

st.sidebar.markdown("---")
st.sidebar.subheader("Filters (Pages 1 & 2)")
contract_opts = [c for c in CONTRACT_ORDER if c in customers["Contract"].unique()]
selected_contracts = st.sidebar.multiselect(
    "Contract", options=contract_opts, default=contract_opts
)
internet_opts = sorted(customers["InternetService"].unique().tolist())
selected_internet = st.sidebar.multiselect(
    "InternetService", options=internet_opts, default=internet_opts
)

filtered = customers[
    customers["Contract"].isin(selected_contracts)
    & customers["InternetService"].isin(selected_internet)
].copy()


def churn_rate_df(df_in, col, order=None):
    tbl = (
        df_in.groupby(col, as_index=False)
        .agg(
            customers=("customerID", "count"),
            churned=("churn_actual", "sum"),
            churn_rate_pct=("churn_actual", lambda s: round(100.0 * s.mean(), 2)),
        )
    )
    if order is not None:
        tbl[col] = pd.Categorical(tbl[col], categories=order, ordered=True)
        tbl = tbl.sort_values(col)
    else:
        tbl = tbl.sort_values("churn_rate_pct", ascending=False)
    return tbl


if page == "Executive Overview":
    st.title("Executive Overview")

    total_cust = len(filtered)
    churned_cust = int(filtered["churn_actual"].sum()) if total_cust else 0
    churn_rate = (100.0 * churned_cust / total_cust) if total_cust else 0.0
    total_rev = float(filtered["MonthlyCharges"].sum()) if total_cust else 0.0
    rev_lost = float(filtered.loc[filtered["churn_actual"] == 1, "MonthlyCharges"].sum()) if total_cust else 0.0
    rev_lost_pct = (100.0 * rev_lost / total_rev) if total_rev else 0.0

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Total Customers", f"{total_cust:,}")
    c2.metric("Churned Customers", f"{churned_cust:,}")
    c3.metric("Churn Rate %", f"{churn_rate:.2f}%")
    c4.metric(
        "Monthly Revenue Lost to Churn",
        f"${rev_lost:,.2f}",
        delta=f"{rev_lost_pct:.2f}% of ${total_rev:,.2f}",
        delta_color="off",
    )

    col_left, col_right = st.columns(2)
    with col_left:
        t_df = churn_rate_df(filtered, "tenure_bucket", order=TENURE_ORDER)
        fig1 = px.bar(
            t_df,
            x="tenure_bucket",
            y="churn_rate_pct",
            text="churn_rate_pct",
            color_discrete_sequence=[COLOR_CHURN],
            title="Newer customers (0-12 months) have the highest churn rate by tenure",
            labels={"tenure_bucket": "Tenure (months)", "churn_rate_pct": "Churn Rate (%)"},
        )
        fig1.update_traces(texttemplate="%{text:.2f}%", textposition="outside")
        fig1.update_layout(yaxis_range=[0, max(t_df["churn_rate_pct"].max() * 1.2, 10)])
        st.plotly_chart(fig1, use_container_width=True)

    with col_right:
        seg_df = (
            filtered.groupby("rule_based_segment", as_index=False)
            .agg(
                monthly_revenue_lost_to_churn=(
                    "MonthlyCharges",
                    lambda s: round(s[filtered.loc[s.index, "churn_actual"] == 1].sum(), 2),
                )
            )
        )
        seg_df["rule_based_segment"] = pd.Categorical(
            seg_df["rule_based_segment"], categories=SEGMENT_ORDER, ordered=True
        )
        seg_df = seg_df.sort_values("rule_based_segment")
        fig2 = px.bar(
            seg_df,
            x="rule_based_segment",
            y="monthly_revenue_lost_to_churn",
            text="monthly_revenue_lost_to_churn",
            color_discrete_sequence=[COLOR_CHURN],
            title="Month-to-month segments drive most monthly revenue lost to churn",
            labels={
                "rule_based_segment": "Rule-Based Segment",
                "monthly_revenue_lost_to_churn": "Monthly Revenue Lost to Churn ($)",
            },
        )
        fig2.update_traces(texttemplate="$%{text:,.0f}", textposition="outside")
        fig2.update_layout(yaxis_range=[0, max(seg_df["monthly_revenue_lost_to_churn"].max() * 1.2, 100)])
        st.plotly_chart(fig2, use_container_width=True)

    con_df = churn_rate_df(filtered, "Contract", order=CONTRACT_ORDER)
    fig3 = px.bar(
        con_df,
        x="Contract",
        y="churn_rate_pct",
        text="churn_rate_pct",
        color_discrete_sequence=[COLOR_CHURN],
        title="Month-to-month contracts churn at over 3x the rate of one-year contracts",
        labels={"Contract": "Contract", "churn_rate_pct": "Churn Rate (%)"},
    )
    fig3.update_traces(texttemplate="%{text:.2f}%", textposition="outside")
    fig3.update_layout(yaxis_range=[0, max(con_df["churn_rate_pct"].max() * 1.2, 10)])
    st.plotly_chart(fig3, use_container_width=True)

elif page == "Customer Analysis":
    st.title("Customer Analysis")

    c1, c2, c3 = st.columns(3)
    with c1:
        pm_df = churn_rate_df(filtered, "PaymentMethod")
        fig_pm = px.bar(
            pm_df,
            x="PaymentMethod",
            y="churn_rate_pct",
            text="churn_rate_pct",
            color_discrete_sequence=[COLOR_CHURN],
            title="Electronic check users show the highest churn rate",
            labels={"PaymentMethod": "Payment Method", "churn_rate_pct": "Churn Rate (%)"},
        )
        fig_pm.update_traces(texttemplate="%{text:.2f}%", textposition="outside")
        fig_pm.update_layout(yaxis_range=[0, max(pm_df["churn_rate_pct"].max() * 1.2, 10)])
        st.plotly_chart(fig_pm, use_container_width=True)

    with c2:
        is_df = churn_rate_df(filtered, "InternetService")
        fig_is = px.bar(
            is_df,
            x="InternetService",
            y="churn_rate_pct",
            text="churn_rate_pct",
            color_discrete_sequence=[COLOR_CHURN],
            title="Fiber optic customers churn more than DSL or No-internet",
            labels={"InternetService": "Internet Service", "churn_rate_pct": "Churn Rate (%)"},
        )
        fig_is.update_traces(texttemplate="%{text:.2f}%", textposition="outside")
        fig_is.update_layout(yaxis_range=[0, max(is_df["churn_rate_pct"].max() * 1.2, 10)])
        st.plotly_chart(fig_is, use_container_width=True)

    with c3:
        ts_df = churn_rate_df(filtered, "TechSupport")
        fig_ts = px.bar(
            ts_df,
            x="TechSupport",
            y="churn_rate_pct",
            text="churn_rate_pct",
            color_discrete_sequence=[COLOR_CHURN],
            title="Customers without tech support churn at much higher rates",
            labels={"TechSupport": "Tech Support", "churn_rate_pct": "Churn Rate (%)"},
        )
        fig_ts.update_traces(texttemplate="%{text:.2f}%", textposition="outside")
        fig_ts.update_layout(yaxis_range=[0, max(ts_df["churn_rate_pct"].max() * 1.2, 10)])
        st.plotly_chart(fig_ts, use_container_width=True)

    hm_df = (
        filtered.groupby(["tenure_bucket", "Contract"], as_index=False)
        .agg(
            customers=("customerID", "count"),
            churn_rate_pct=("churn_actual", lambda s: round(100.0 * s.mean(), 2)),
        )
    )
    rate_pivot = hm_df.pivot(index="tenure_bucket", columns="Contract", values="churn_rate_pct").reindex(
        index=TENURE_ORDER, columns=[c for c in CONTRACT_ORDER if c in hm_df["Contract"].unique()]
    )
    count_pivot = hm_df.pivot(index="tenure_bucket", columns="Contract", values="customers").reindex(
        index=TENURE_ORDER, columns=rate_pivot.columns
    )

    text_matrix = [
        [
            f"{rate_pivot.loc[r, c]:.1f}%<br>(n={int(count_pivot.loc[r, c])})"
            if pd.notna(rate_pivot.loc[r, c])
            else ""
            for c in rate_pivot.columns
        ]
        for r in rate_pivot.index
    ]

    fig_hm = go.Figure(
        data=go.Heatmap(
            z=rate_pivot.values,
            x=list(rate_pivot.columns),
            y=list(rate_pivot.index),
            text=text_matrix,
            texttemplate="%{text}",
            colorscale=[[0, COLOR_RETAINED], [1, COLOR_CHURN]],
            colorbar=dict(title="Churn Rate (%)"),
            hovertemplate="Tenure: %{y}<br>Contract: %{x}<br>%{text}<extra></extra>",
        )
    )
    fig_hm.update_layout(
        title="Churn rate by tenure and contract (cell labels show churn % and customer count)",
        xaxis_title="Contract",
        yaxis_title="Tenure (months)",
        height=420,
    )
    st.plotly_chart(fig_hm, use_container_width=True)

else:
    st.title("Retention Strategy")

    active_df = customers[customers["status"] == "Active"]
    active_high_df = active_df[active_df["risk_band"] == "High"].sort_values("risk_score", ascending=False)

    c1, c2, c3 = st.columns(3)
    c1.metric("Active Customers", f"{len(active_df):,}")
    c2.metric("Active High-Risk Customers", f"{len(active_high_df):,}")
    c3.metric("Revenue of Active High-Risk Customers", f"${active_high_df['MonthlyCharges'].sum():,.2f}")

    col_left, col_right = st.columns(2)
    with col_left:
        rb_df = churn_rate_df(customers, "risk_band", order=RISK_BAND_ORDER)
        fig_rb = px.bar(
            rb_df,
            x="risk_band",
            y="churn_rate_pct",
            text="churn_rate_pct",
            color_discrete_sequence=[COLOR_CHURN],
            title="High risk band captures a 56.47% observed churn rate across all customers",
            labels={"risk_band": "Risk Band", "churn_rate_pct": "Observed Churn Rate (%)"},
        )
        fig_rb.update_traces(texttemplate="%{text:.2f}%", textposition="outside")
        fig_rb.update_layout(yaxis_range=[0, max(rb_df["churn_rate_pct"].max() * 1.2, 10)])
        st.plotly_chart(fig_rb, use_container_width=True)

    with col_right:
        fig_gains = px.line(
            gains_table,
            x="decile",
            y="cum_gains_pct",
            markers=True,
            color_discrete_sequence=[COLOR_DARK],
            title="Top 30% of customers by risk score capture 64.44% of all churners",
            labels={"decile": "Risk Score Decile", "cum_gains_pct": "Cumulative Churners Captured (%)"},
        )
        fig_gains.update_layout(yaxis_range=[0, 105])
        st.plotly_chart(fig_gains, use_container_width=True)

    st.subheader("Active High-Risk Customers (Sorted by Risk Score Descending)")
    display_cols = [
        "customerID", "risk_score", "rule_based_segment", "Contract", "tenure", "MonthlyCharges"
    ]
    st.dataframe(active_high_df[display_cols], use_container_width=True, height=300)
    st.download_button(
        label="Download Active High-Risk Customers (CSV)",
        data=active_high_df[display_cols].to_csv(index=False).encode("utf-8"),
        file_name="active_high_risk_customers.csv",
        mime="text/csv",
    )

    st.subheader("Segment-Wise Retention Actions")
    actions_df = pd.DataFrame(
        [
            {
                "Rule-Based Segment": "New month-to-month",
                "Draft Retention Action": "Prioritize early-lifecycle onboarding check-ins, proactive tech-support outreach, and introductory incentives to migrate onto a one-year contract.",
            },
            {
                "Rule-Based Segment": "Established month-to-month",
                "Draft Retention Action": "Offer loyalty-based annual contract upgrades, bundled add-on discounts, and automatic payment incentives to reduce month-to-month flexibility risk.",
            },
            {
                "Rule-Based Segment": "One-year contract",
                "Draft Retention Action": "Engage ahead of contract renewal with multi-year upgrade offers and service-quality reviews to lock in longer-term retention.",
            },
            {
                "Rule-Based Segment": "Two-year contract",
                "Draft Retention Action": "Maintain satisfaction with periodic account health checks and referral/loyalty perks; monitor ahead of term expiration.",
            },
        ]
    )
    st.table(actions_df)

    st.caption(
        "Risk bands are based on a logistic regression model; scores are out-of-sample and are not calibrated probabilities."
    )
