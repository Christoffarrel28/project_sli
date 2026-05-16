import streamlit as st

from services.factor_service import (
    create_master_activity,
    get_master_activities,
    create_emission_factor
)

from services.impact_category_service import (
    create_impact_category,
    get_impact_categories
)


def render_factor_ui(db):

    st.header("Master Activity")

    activity_name = st.text_input(
        "Activity Name"
    )

    default_unit = st.text_input(
        "Default Unit"
    )

    category = st.text_input(
        "Category"
    )

    if st.button("Tambah Master Activity"):

        create_master_activity(
            db,
            activity_name,
            default_unit,
            category
        )

        st.success(
            "Master activity dibuat"
        )

    st.divider()

    st.header("Impact Category")

    impact_name = st.text_input(
        "Impact Category Name"
    )

    impact_description = st.text_input(
        "Description"
    )

    if st.button("Tambah Impact Category"):

        create_impact_category(
            db,
            impact_name,
            impact_description
        )

        st.success(
            "Impact category dibuat"
        )

    st.divider()

    st.header("Emission Factor")

    activities = get_master_activities(db)

    categories = get_impact_categories(db)

    if not activities or not categories:

        st.warning(
            "Lengkapi activity dan category"
        )

        return

    activity_options = {
        activity.name: activity.id
        for activity in activities
    }

    category_options = {
        category.name: category.id
        for category in categories
    }

    selected_activity = st.selectbox(
        "Master Activity",
        options=list(activity_options.keys())
    )

    selected_category = st.selectbox(
        "Impact Category",
        options=list(category_options.keys())
    )

    factor = st.number_input(
        "Factor",
        min_value=0.0
    )

    unit = st.text_input(
        "Impact Unit"
    )

    if st.button("Tambah Emission Factor"):

        create_emission_factor(
            db,
            activity_options[selected_activity],
            category_options[selected_category],
            factor,
            unit
        )

        st.success(
            "Emission factor dibuat"
        )