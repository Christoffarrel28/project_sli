from database.models import (
    Scenario,
    EmissionFactor
)



def compare_scenarios(db):

    scenarios = db.query(
        Scenario
    ).all()

    comparison_data = {}

    for scenario in scenarios:

        scenario_result = {}

        for product in scenario.products:

            for stage in product.stages:

                for activity in stage.activities:

                    factors = db.query(
                        EmissionFactor
                    ).filter(
                        EmissionFactor.master_activity_id
                        == activity.master_activity_id
                    ).all()

                    for factor in factors:

                        category = (
                            factor.impact_category.name
                        )

                        impact = (
                            activity.amount *
                            factor.factor
                        )

                        if category not in scenario_result:

                            scenario_result[
                                category
                            ] = 0

                        scenario_result[
                            category
                        ] += impact

        comparison_data[
            scenario.name
        ] = scenario_result

    return comparison_data