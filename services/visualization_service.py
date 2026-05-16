import plotly.express as px


# =========================================
# BAR CHART
# =========================================

def create_bar_chart(df):

    fig = px.bar(
        df,
        x="activity",
        y="impact",
        color="impact_category",
        title="Impact per Activity",
        hover_data=[
            "amount",
            "unit",
            "impact_unit"
        ]
    )

    fig.update_layout(
        xaxis_title="Activity",
        yaxis_title="Impact",
        height=500
    )

    return fig


# =========================================
# PIE CHART
# =========================================

def create_pie_chart(df):

    grouped = df.groupby(
        "impact_category",
        as_index=False
    )["impact"].sum()

    fig = px.pie(
        grouped,
        names="impact_category",
        values="impact",
        title="Impact Distribution"
    )

    fig.update_traces(
        textposition="inside",
        textinfo="percent+label"
    )

    return fig


# =========================================
# TREEMAP
# =========================================

def create_treemap(df):

    fig = px.treemap(
        df,
        path=[
            "impact_category",
            "activity"
        ],
        values="impact",
        title="Impact Contribution Treemap"
    )

    return fig


# =========================================
# SUNBURST
# =========================================

def create_sunburst(df):

    fig = px.sunburst(
        df,
        path=[
            "impact_category",
            "activity"
        ],
        values="impact",
        title="Impact Hierarchy"
    )

    return fig