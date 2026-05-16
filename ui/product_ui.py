import streamlit as st

from services.product_service import (
    create_product,
    get_products
)

from services.scenario_service import (
    get_scenarios
)


def render_product_ui(db):

    st.header("Product")

    product_name = st.text_input(
        "Product Name"
    )

    industry = st.text_input(
        "Industry"
    )

    scenarios = get_scenarios(db)

    scenario_options = {
        scenario.name: scenario.id
        for scenario in scenarios
    }

    selected_scenario = st.selectbox(
        "Scenario",
        options=list(scenario_options.keys())
    )

    if st.button("Tambah Product"):

        if not product_name:

            st.error(
                "Nama product wajib diisi"
            )

            return

        create_product(
            db,
            product_name,
            industry,
            scenario_options[selected_scenario]
        )

        st.success(
            "Product berhasil dibuat"
        )

    st.subheader("Daftar Product")

    products = get_products(db)

    for product in products:

        st.write(
            f"""
            {product.id} -
            {product.name}
            ({product.industry})
            """
        )