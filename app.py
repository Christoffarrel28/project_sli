import streamlit as st

from database.db import (
    engine,
    SessionLocal
)

from database.models import Base

from ui.scenario_ui import (
    render_scenario_ui
)

from ui.product_ui import (
    render_product_ui
)

from ui.stage_ui import (
    render_stage_ui
)

from ui.activity_ui import (
    render_activity_ui
)

from ui.factor_ui import (
    render_factor_ui
)

from ui.template_ui import (
    render_template_ui
)

from ui.template_apply_ui import (
    render_template_apply_ui
)

from ui.dashboard_ui import (
    render_dashboard_ui
)

from ui.comparison_ui import (
    render_comparison_ui
)

# ====================================
# DATABASE INIT
# ====================================

Base.metadata.create_all(bind=engine)

db = SessionLocal()

# ====================================
# PAGE CONFIG
# ====================================

st.set_page_config(
    page_title="Mini LCA",
    layout="wide"
)

st.title("Mini LCA System")

st.caption(
    "Simple Environmental Impact Assessment Tool"
)

# ====================================
# SIDEBAR
# ====================================

menu = st.sidebar.radio(
    "Navigation",
    [
        "Scenario",
        "Product",
        "Lifecycle",
        "Impact",
        "Template",
        "Dashboard",
        "Comparison"
    ]
)

# ====================================
# PAGE ROUTING
# ====================================

if menu == "Scenario":

    render_scenario_ui(db)

elif menu == "Product":

    render_product_ui(db)

elif menu == "Lifecycle":

    render_stage_ui(db)

    st.divider()

    render_activity_ui(db)

elif menu == "Impact":

    render_factor_ui(db)

elif menu == "Template":

    render_template_ui(db)

    st.divider()

    render_template_apply_ui(db)

elif menu == "Dashboard":

    render_dashboard_ui(db)

elif menu == "Comparison":

    render_comparison_ui(db)