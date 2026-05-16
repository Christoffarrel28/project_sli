from sqlalchemy import (
    Column,
    Integer,
    String,
    Float,
    ForeignKey
)

from sqlalchemy.orm import (
    declarative_base,
    relationship
)

Base = declarative_base()

# =====================================================
# SCENARIO
# =====================================================

class Scenario(Base):

    __tablename__ = "scenarios"

    id = Column(Integer, primary_key=True)

    name = Column(
        String,
        unique=True,
        nullable=False
    )

    description = Column(String)

    products = relationship(
        "Product",
        back_populates="scenario"
    )

# =====================================================
# PRODUCT
# =====================================================

class Product(Base):

    __tablename__ = "products"

    id = Column(Integer, primary_key=True)

    name = Column(
        String,
        nullable=False
    )

    industry = Column(String)

    scenario_id = Column(
        Integer,
        ForeignKey("scenarios.id")
    )

    scenario = relationship(
        "Scenario",
        back_populates="products"
    )

    stages = relationship(
        "LifecycleStage",
        back_populates="product"
    )

# =====================================================
# LIFECYCLE STAGE
# =====================================================

class LifecycleStage(Base):

    __tablename__ = "lifecycle_stages"

    id = Column(Integer, primary_key=True)

    name = Column(
        String,
        nullable=False
    )

    product_id = Column(
        Integer,
        ForeignKey("products.id")
    )

    product = relationship(
        "Product",
        back_populates="stages"
    )

    activities = relationship(
        "Activity",
        back_populates="stage"
    )

# =====================================================
# MASTER ACTIVITY
# =====================================================

class MasterActivity(Base):

    __tablename__ = "master_activities"

    id = Column(Integer, primary_key=True)

    name = Column(
        String,
        unique=True,
        nullable=False
    )

    default_unit = Column(String)

    category = Column(String)

    activities = relationship(
        "Activity",
        back_populates="master_activity"
    )

    emission_factors = relationship(
        "EmissionFactor",
        back_populates="master_activity"
    )

# =====================================================
# ACTIVITY
# =====================================================

class Activity(Base):

    __tablename__ = "activities"

    id = Column(Integer, primary_key=True)

    name = Column(
        String,
        nullable=False
    )

    amount = Column(Float)

    unit = Column(String)

    stage_id = Column(
        Integer,
        ForeignKey("lifecycle_stages.id")
    )

    master_activity_id = Column(
        Integer,
        ForeignKey("master_activities.id")
    )

    stage = relationship(
        "LifecycleStage",
        back_populates="activities"
    )

    master_activity = relationship(
        "MasterActivity",
        back_populates="activities"
    )

# =====================================================
# IMPACT CATEGORY
# =====================================================

class ImpactCategory(Base):

    __tablename__ = "impact_categories"

    id = Column(Integer, primary_key=True)

    name = Column(
        String,
        unique=True,
        nullable=False
    )

    description = Column(String)

    factors = relationship(
        "EmissionFactor",
        back_populates="impact_category"
    )

# =====================================================
# EMISSION FACTOR
# =====================================================

class EmissionFactor(Base):

    __tablename__ = "emission_factors"

    id = Column(Integer, primary_key=True)

    master_activity_id = Column(
        Integer,
        ForeignKey("master_activities.id")
    )

    impact_category_id = Column(
        Integer,
        ForeignKey("impact_categories.id")
    )

    factor = Column(Float)

    unit = Column(String)

    master_activity = relationship(
        "MasterActivity",
        back_populates="emission_factors"
    )

    impact_category = relationship(
        "ImpactCategory",
        back_populates="factors"
    )

# =====================================================
# INDUSTRY TEMPLATE
# =====================================================

class IndustryTemplate(Base):

    __tablename__ = "industry_templates"

    id = Column(Integer, primary_key=True)

    name = Column(
        String,
        unique=True,
        nullable=False
    )

    stages = relationship(
        "StageTemplate",
        back_populates="industry"
    )

# =====================================================
# STAGE TEMPLATE
# =====================================================

class StageTemplate(Base):

    __tablename__ = "stage_templates"

    id = Column(Integer, primary_key=True)

    name = Column(String)

    industry_id = Column(
        Integer,
        ForeignKey("industry_templates.id")
    )

    industry = relationship(
        "IndustryTemplate",
        back_populates="stages"
    )

    activities = relationship(
        "ActivityTemplate",
        back_populates="stage"
    )

# =====================================================
# ACTIVITY TEMPLATE
# =====================================================

class ActivityTemplate(Base):

    __tablename__ = "activity_templates"

    id = Column(Integer, primary_key=True)

    estimated_amount = Column(Float)

    stage_template_id = Column(
        Integer,
        ForeignKey("stage_templates.id")
    )

    master_activity_id = Column(
        Integer,
        ForeignKey("master_activities.id")
    )

    stage = relationship(
        "StageTemplate",
        back_populates="activities"
    )

    master_activity = relationship(
        "MasterActivity"
    )