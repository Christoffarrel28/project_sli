from database.models import (
    MasterActivity,
    EmissionFactor
)



def create_master_activity(
    db,
    name,
    default_unit,
    category
):

    existing = db.query(MasterActivity).filter(
        MasterActivity.name == name
    ).first()

    if existing:
        return existing

    activity = MasterActivity(
        name=name,
        default_unit=default_unit,
        category=category
    )

    db.add(activity)

    db.commit()

    db.refresh(activity)

    return activity



def get_master_activities(db):

    return db.query(
        MasterActivity
    ).all()



def get_master_activity_by_id(
    db,
    activity_id
):

    return db.query(MasterActivity).filter(
        MasterActivity.id == activity_id
    ).first()



def create_emission_factor(
    db,
    master_activity_id,
    impact_category_id,
    factor,
    unit
):

    emission = EmissionFactor(
        master_activity_id=master_activity_id,
        impact_category_id=impact_category_id,
        factor=factor,
        unit=unit
    )

    db.add(emission)

    db.commit()

    db.refresh(emission)

    return emission



def get_emission_factors(db):

    return db.query(
        EmissionFactor
    ).all()