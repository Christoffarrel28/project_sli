from database.models import (
    Scenario
)



def create_scenario(
    db,
    name,
    description
):

    existing = db.query(Scenario).filter(
        Scenario.name == name
    ).first()

    if existing:
        return existing

    scenario = Scenario(
        name=name,
        description=description
    )

    db.add(scenario)

    db.commit()

    db.refresh(scenario)

    return scenario



def get_scenarios(db):

    return db.query(
        Scenario
    ).all()