from database.models import (
    IndustryTemplate,
    StageTemplate,
    ActivityTemplate,
    LifecycleStage,
    Activity,
    MasterActivity
)



def create_industry_template(
    db,
    name
):

    existing = db.query(IndustryTemplate).filter(
        IndustryTemplate.name == name
    ).first()

    if existing:
        return existing

    industry = IndustryTemplate(
        name=name
    )

    db.add(industry)

    db.commit()

    db.refresh(industry)

    return industry



def get_industry_templates(db):

    return db.query(
        IndustryTemplate
    ).all()



def create_stage_template(
    db,
    industry_id,
    name
):

    stage = StageTemplate(
        industry_id=industry_id,
        name=name
    )

    db.add(stage)

    db.commit()

    db.refresh(stage)

    return stage



def get_stage_templates(db):

    return db.query(StageTemplate).all()



def create_activity_template(
    db,
    stage_template_id,
    master_activity_id,
    estimated_amount
):

    activity = ActivityTemplate(
        stage_template_id=stage_template_id,
        master_activity_id=master_activity_id,
        estimated_amount=estimated_amount
    )

    db.add(activity)

    db.commit()

    db.refresh(activity)

    return activity



def apply_industry_template(
    db,
    product,
    industry_template
):

    for stage_template in industry_template.stages:

        new_stage = LifecycleStage(
            name=stage_template.name,
            product_id=product.id
        )

        db.add(new_stage)

        db.commit()

        db.refresh(new_stage)

        for activity_template in (
            stage_template.activities
        ):

            master_activity = db.query(
                MasterActivity
            ).filter(
                MasterActivity.id ==
                activity_template.master_activity_id
            ).first()

            activity = Activity(
                name=master_activity.name,
                amount=activity_template.estimated_amount,
                unit=master_activity.default_unit,
                stage_id=new_stage.id,
                master_activity_id=master_activity.id
            )

            db.add(activity)

        db.commit()