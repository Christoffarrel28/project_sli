from database.models import (
    ImpactCategory
)



def create_impact_category(
    db,
    name,
    description
):

    existing = db.query(ImpactCategory).filter(
        ImpactCategory.name == name
    ).first()

    if existing:
        return existing

    category = ImpactCategory(
        name=name,
        description=description
    )

    db.add(category)

    db.commit()

    db.refresh(category)

    return category



def get_impact_categories(db):

    return db.query(
        ImpactCategory
    ).all()