import streamlit as st
import pandas as pd

from services.impact_service import (
    calculate_impacts
)

from services.visualization_service import (
    create_bar_chart,
    create_pie_chart,
    create_treemap,
    create_sunburst
)


def render_dashboard_ui(db):

    st.header("Impact Dashboard")

    # =========================================
    # CALCULATE IMPACTS
    # =========================================

    impact_data, total_impacts = (
        calculate_impacts(db)
    )

    # =========================================
    # EMPTY CHECK
    # =========================================

    if not impact_data:

        st.warning(
            "Belum ada data impact"
        )

        return

    # =========================================
    # DATAFRAME
    # =========================================

    df = pd.DataFrame(impact_data)

    # =========================================
    # SUMMARY METRICS
    # =========================================

    st.subheader("Impact Summary")

    metric_columns = st.columns(
        len(total_impacts)
    )

    for index, (
        category,
        value
    ) in enumerate(total_impacts.items()):

        metric_columns[index].metric(
            label=category,
            value=round(value, 2)
        )

    # =========================================
    # DATA TABLE
    # =========================================

    st.subheader("Impact Table")

    st.dataframe(
        df,
        use_container_width=True
    )

    # =========================================
    # BAR CHART
    # =========================================

    st.subheader("Impact per Activity")

    bar_chart = create_bar_chart(df)

    st.plotly_chart(
        bar_chart,
        use_container_width=True
    )

    # =========================================
    # PIE CHART
    # =========================================

    st.subheader("Impact Distribution")

    pie_chart = create_pie_chart(df)

    st.plotly_chart(
        pie_chart,
        use_container_width=True
    )

    # =========================================
    # TREEMAP
    # =========================================

    st.subheader("Impact Contribution Treemap")

    treemap = create_treemap(df)

    st.plotly_chart(
        treemap,
        use_container_width=True
    )

    # =========================================
    # SUNBURST
    # =========================================

    st.subheader("Impact Hierarchy")

    sunburst = create_sunburst(df)

    st.plotly_chart(
        sunburst,
        use_container_width=True
    )

    # =========================================
    # TOP CONTRIBUTOR
    # =========================================

    st.subheader("Top Impact Contributor")

    top_activity = df.sort_values(
        by="impact",
        ascending=False
    ).iloc[0]

    st.error(
        f"""
        Aktivitas dengan impact tertinggi:

        {top_activity['activity']}

        Impact:
        {round(top_activity['impact'], 2)}

        Category:
        {top_activity['impact_category']}
        """
    )

    # =========================================
    # RECOMMENDATION ENGINE
    # =========================================

    st.subheader("Recommendation")

    highest_category = max(
        total_impacts,
        key=total_impacts.get
    )

    if highest_category == "CO2":

        st.warning(
            """
            CO2 impact cukup tinggi.

            Recommendation:
            - gunakan renewable energy
            - optimasi konsumsi listrik
            - kurangi fuel consumption
            """
        )

    elif highest_category == "Water":

        st.warning(
            """
            Water usage cukup tinggi.

            Recommendation:
            - optimasi water recycling
            - gunakan water efficient process
            """
        )

    else:

        st.info(
            """
            Lakukan optimasi pada aktivitas
            dengan kontribusi impact tertinggi.
            """
        )

    # =========================================
    # RAW DATA EXPANDER
    # =========================================

    with st.expander("Lihat Raw Data"):

        st.write(df)

    # =========================================
    # DOWNLOAD CSV
    # =========================================

    csv = df.to_csv(index=False)

    st.download_button(
        label="Download CSV",
        data=csv,
        file_name="impact_analysis.csv",
        mime="text/csv"
    )