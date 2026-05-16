from database.models import (
    Activity,
    EmissionFactor
)



def calculate_impacts(db):

    activities = db.query(Activity).all()

    impact_data = []

    total_impacts = {}

    for activity in activities:

        factors = db.query(
            EmissionFactor
        ).filter(
            EmissionFactor.master_activity_id
            == activity.master_activity_id
        ).all()

        for factor in factors:

            impact_value = (
                activity.amount *
                factor.factor
            )

            category_name = (
                factor.impact_category.name
            )

            if category_name not in total_impacts:

                total_impacts[
                    category_name
                ] = 0

            total_impacts[
                category_name
            ] += impact_value

            impact_data.append({
                "activity": activity.name,
                "amount": activity.amount,
                "unit": activity.unit,
                "impact_category": category_name,
                "impact": impact_value,
                "impact_unit": factor.unit
            })

    return impact_data, total_impacts