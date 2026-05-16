import streamlit as st

from services.product_service import (
    get_products,
    create_stage
)


def render_stage_ui(db):

    st.header("Lifecycle Stage")

    products = get_products(db)

    if not products:

        st.warning(
            "Tambahkan product dulu"
        )

        return

    product_options = {
        product.name: product.id
        for product in products
    }

    selected_product = st.selectbox(
        "Pilih Product",
        options=list(product_options.keys())
    )

    stage_name = st.text_input(
        "Nama Stage"
    )

    if st.button("Tambah Stage"):

        create_stage(
            db,
            stage_name,
            product_options[selected_product]
        )

        st.success(
            "Stage berhasil dibuat"
        )