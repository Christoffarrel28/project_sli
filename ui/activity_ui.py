import streamlit as st

from services.product_service import (
    get_stages,
    create_activity
)

from services.factor_service import (
    get_master_activities
)


def render_activity_ui(db):

    st.header("Activity")

    stages = get_stages(db)

    master_activities = (
        get_master_activities(db)
    )

    if not stages:

        st.warning(
            "Tambahkan stage dulu"
        )

        return

    if not master_activities:

        st.warning(
            "Tambahkan master activity dulu"
        )

        return

    stage_options = {
        stage.name: stage.id
        for stage in stages
    }

    activity_options = {
        activity.name: activity.id
        for activity in master_activities
    }

    selected_stage = st.selectbox(
        "Pilih Stage",
        options=list(stage_options.keys())
    )

    selected_activity = st.selectbox(
        "Master Activity",
        options=list(activity_options.keys())
    )

    amount = st.number_input(
        "Amount",
        min_value=0.0
    )

    selected_master = next(
        activity
        for activity in master_activities
        if activity.name == selected_activity
    )

    st.info(
        f"Unit default: "
        f"{selected_master.default_unit}"
    )

    if st.button("Tambah Activity"):

        create_activity(
            db,
            selected_activity,
            amount,
            selected_master.default_unit,
            stage_options[selected_stage],
            activity_options[selected_activity]
        )

        st.success(
            "Activity berhasil dibuat"
        )