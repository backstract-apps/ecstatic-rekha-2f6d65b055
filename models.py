from sqlalchemy.ext.declarative import as_declarative, declared_attr
from sqlalchemy.orm import class_mapper
import uuid
from datetime import datetime
from decimal import Decimal

from sqlalchemy import Column, Integer, String, Boolean, DateTime, Time, Float, Text, ForeignKey, JSON, Numeric, Date, \
    TIMESTAMP, UUID, LargeBinary, text, Interval
from sqlalchemy.types import Enum
from sqlalchemy.ext.declarative import declarative_base


@as_declarative()
class Base:
    id: int
    __name__: str

    # Auto-generate table name if not provided
    @declared_attr
    def __tablename__(cls):
        return cls.__name__.lower()

    # Generic to_dict() method
    def to_dict(self):
        """
        Converts the SQLAlchemy model instance to a dictionary, ensuring UUID fields are converted to strings.
        """
        result = {}
        for column in class_mapper(self.__class__).columns:
            value = getattr(self, column.key)
                # Handle UUID fields
            if isinstance(value, uuid.UUID):
                value = str(value)
            # Handle datetime fields
            elif isinstance(value, datetime):
                value = value.isoformat()  # Convert to ISO 8601 string
            # Handle Decimal fields
            elif isinstance(value, Decimal):
                value = float(value)

            result[column.key] = value
        return result




class Users(Base):
    __tablename__ = 'users'
    id = Column(Integer, primary_key=True, autoincrement=True )
    email = Column(String, primary_key=False )
    password_hash = Column(String, primary_key=False )
    name = Column(String, primary_key=False )
    role = Column(String, primary_key=False )
    created_at_dt = Column(DateTime, primary_key=False )


class SolarPlants(Base):
    __tablename__ = 'solar_plants'
    id = Column(Integer, primary_key=True, autoincrement=True )
    owner_id = Column(Integer, primary_key=False )
    name = Column(String, primary_key=False )
    capacity_mw = Column(Float, primary_key=False )
    location_lat = Column(Float, primary_key=False )
    location_lon = Column(Float, primary_key=False )
    created_at_dt = Column(DateTime, primary_key=False )


class GenerationData(Base):
    __tablename__ = 'generation_data'
    id = Column(Integer, primary_key=True, autoincrement=True )
    plant_id = Column(Integer, primary_key=False )
    timestamp_dt = Column(DateTime, primary_key=False )
    mw_generated = Column(Float, primary_key=False )
    irradiance = Column(Float, primary_key=False )
    temperature = Column(Float, primary_key=False )


class CreditBatches(Base):
    __tablename__ = 'credit_batches'
    id = Column(Integer, primary_key=True, autoincrement=True )
    plant_id = Column(Integer, primary_key=False )
    credit_type = Column(String, primary_key=False )
    quantity = Column(Integer, primary_key=False )
    status = Column(String, primary_key=False )
    created_at_dt = Column(DateTime, primary_key=False )


class VerificationLogs(Base):
    __tablename__ = 'verification_logs'
    id = Column(Integer, primary_key=True, autoincrement=True )
    batch_id = Column(Integer, primary_key=False )
    verifier_id = Column(Integer, primary_key=False )
    action = Column(String, primary_key=False )
    notes = Column(String, primary_key=False )
    created_at_dt = Column(DateTime, primary_key=False )


