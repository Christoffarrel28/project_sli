import streamlit as st

from services.template_service import (
    apply_industry_template,
    get_industry_templates
)

from services.product_service import (
    get_products
)


def render_template_apply_ui(db):

    st.header("Apply Template")

    products = get_products(db)

    templates = get_industry_templates(db)

    if not products or not templates:

        return

    product_options = {
        product.name: product
        for product in products
    }

    template_options = {
        template.name: template
        for template in templates
    }

    selected_product = st.selectbox(
        "Product",
        options=list(product_options.keys())
    )

    selected_template = st.selectbox(
        "Template",
        options=list(template_options.keys())
    )

    if st.button("Apply Template"):

        apply_industry_template(
            db,
            product_options[selected_product],
            template_options[selected_template]
        )

        st.success(
            "Template berhasil diterapkan"
        )