from database.models import (
    Product,
    LifecycleStage,
    Activity
)


def create_product(
    db,
    name,
    industry,
    scenario_id=None
):

    product = Product(
        name=name,
        industry=industry,
        scenario_id=scenario_id
    )

    db.add(product)

    db.commit()

    db.refresh(product)

    return product



def get_products(db):

    return db.query(Product).all()



def get_product_by_id(db, product_id):

    return db.query(Product).filter(
        Product.id == product_id
    ).first()



def create_stage(
    db,
    name,
    product_id
):

    stage = LifecycleStage(
        name=name,
        product_id=product_id
    )

    db.add(stage)

    db.commit()

    db.refresh(stage)

    return stage



def get_stages(db):

    return db.query(LifecycleStage).all()



def create_activity(
    db,
    name,
    amount,
    unit,
    stage_id,
    master_activity_id
):

    activity = Activity(
        name=name,
        amount=amount,
        unit=unit,
        stage_id=stage_id,
        master_activity_id=master_activity_id
    )

    db.add(activity)

    db.commit()

    db.refresh(activity)

    return activity



def get_activities(db):

    return db.query(Activity).all()