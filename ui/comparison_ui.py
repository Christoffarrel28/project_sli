import streamlit as st
import pandas as pd

from services.comparison_service import (
    compare_scenarios
)


def render_comparison_ui(db):

    st.header(
        "Scenario Comparison"
    )

    comparison_data = (
        compare_scenarios(db)
    )

    if not comparison_data:

        st.warning(
            "Belum ada scenario"
        )

        return

    rows = []

    for scenario, impacts in (
        comparison_data.items()
    ):

        row = {
            "Scenario": scenario
        }

        row.update(impacts)

        rows.append(row)

    df = pd.DataFrame(rows)

    st.dataframe(df)