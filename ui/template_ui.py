import streamlit as st

from services.template_service import (
    create_industry_template,
    get_industry_templates,
    create_stage_template,
    create_activity_template,
    get_stage_templates
)

from services.factor_service import (
    get_master_activities
)


def render_template_ui(db):

    st.header("Industry Template")

    template_name = st.text_input(
        "Template Name"
    )

    if st.button("Tambah Template"):

        create_industry_template(
            db,
            template_name
        )

        st.success(
            "Template dibuat"
        )

    templates = get_industry_templates(db)

    if not templates:

        return

    template_options = {
        template.name: template.id
        for template in templates
    }

    selected_template = st.selectbox(
        "Pilih Template",
        options=list(template_options.keys())
    )

    st.subheader("Tambah Stage Template")

    stage_name = st.text_input(
        "Stage Template"
    )

    if st.button("Tambah Stage Template"):

        create_stage_template(
            db,
            template_options[selected_template],
            stage_name
        )

        st.success(
            "Stage template dibuat"
        )

    stages = get_stage_templates(db)

    if not stages:

        return

    stage_options = {
        stage.name: stage.id
        for stage in stages
    }

    activities = get_master_activities(db)

    if not activities:

        return

    activity_options = {
        activity.name: activity.id
        for activity in activities
    }

    st.subheader("Tambah Activity Template")

    selected_stage = st.selectbox(
        "Stage",
        options=list(stage_options.keys())
    )

    selected_activity = st.selectbox(
        "Activity",
        options=list(activity_options.keys())
    )

    estimated_amount = st.number_input(
        "Estimated Amount",
        min_value=0.0
    )

    if st.button("Tambah Activity Template"):

        create_activity_template(
            db,
            stage_options[selected_stage],
            activity_options[selected_activity],
            estimated_amount
        )

        st.success(
            "Activity template dibuat"
        )