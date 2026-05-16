import streamlit as st

from services.scenario_service import (
    create_scenario,
    get_scenarios
)


def render_scenario_ui(db):

    st.header("Scenario")

    name = st.text_input(
        "Scenario Name"
    )

    description = st.text_input(
        "Description"
    )

    if st.button("Tambah Scenario"):

        create_scenario(
            db,
            name,
            description
        )

        st.success(
            "Scenario dibuat"
        )

    scenarios = get_scenarios(db)

    for scenario in scenarios:

        st.write(
            f"""
            {scenario.id} -
            {scenario.name}
            """
        )