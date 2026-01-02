from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Users(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    name: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    name: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class SolarPlants(BaseModel):
    owner_id: Optional[int]=None
    name: Optional[str]=None
    capacity_mw: Optional[float]=None
    location_lat: Optional[float]=None
    location_lon: Optional[float]=None
    created_at_dt: Optional[Any]=None


class ReadSolarPlants(BaseModel):
    owner_id: Optional[int]=None
    name: Optional[str]=None
    capacity_mw: Optional[float]=None
    location_lat: Optional[float]=None
    location_lon: Optional[float]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class GenerationData(BaseModel):
    plant_id: Optional[int]=None
    timestamp_dt: Optional[Any]=None
    mw_generated: Optional[float]=None
    irradiance: Optional[float]=None
    temperature: Optional[float]=None


class ReadGenerationData(BaseModel):
    plant_id: Optional[int]=None
    timestamp_dt: Optional[Any]=None
    mw_generated: Optional[float]=None
    irradiance: Optional[float]=None
    temperature: Optional[float]=None
    class Config:
        from_attributes = True


class CreditBatches(BaseModel):
    plant_id: Optional[int]=None
    credit_type: Optional[str]=None
    quantity: Optional[int]=None
    status: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadCreditBatches(BaseModel):
    plant_id: Optional[int]=None
    credit_type: Optional[str]=None
    quantity: Optional[int]=None
    status: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class VerificationLogs(BaseModel):
    batch_id: Optional[int]=None
    verifier_id: Optional[int]=None
    action: Optional[str]=None
    notes: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadVerificationLogs(BaseModel):
    batch_id: Optional[int]=None
    verifier_id: Optional[int]=None
    action: Optional[str]=None
    notes: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PutUsersId(BaseModel):
    id: int = Field(...)
    email: Optional[str]=None
    password_hash: Optional[str]=None
    name: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostSolarPlants(BaseModel):
    owner_id: Optional[int]=None
    name: Optional[str]=None
    capacity_mw: Optional[Any]=None
    location_lat: Optional[Any]=None
    location_lon: Optional[Any]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutSolarPlantsId(BaseModel):
    id: int = Field(...)
    owner_id: Optional[int]=None
    name: Optional[str]=None
    capacity_mw: Optional[Any]=None
    location_lat: Optional[Any]=None
    location_lon: Optional[Any]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostCreditBatches(BaseModel):
    plant_id: Optional[int]=None
    credit_type: Optional[str]=None
    quantity: Optional[int]=None
    status: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutCreditBatchesId(BaseModel):
    id: int = Field(...)
    plant_id: Optional[int]=None
    credit_type: Optional[str]=None
    quantity: Optional[int]=None
    status: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostGenerationData(BaseModel):
    plant_id: Optional[int]=None
    timestamp_dt: Optional[str]=None
    mw_generated: Optional[Any]=None
    irradiance: Optional[Any]=None
    temperature: Optional[Any]=None

    class Config:
        from_attributes = True



class PutGenerationDataId(BaseModel):
    id: int = Field(...)
    plant_id: Optional[int]=None
    timestamp_dt: Optional[str]=None
    mw_generated: Optional[Any]=None
    irradiance: Optional[Any]=None
    temperature: Optional[Any]=None

    class Config:
        from_attributes = True



class PostVerificationLogs(BaseModel):
    batch_id: Optional[int]=None
    verifier_id: Optional[int]=None
    action: Optional[str]=None
    notes: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutVerificationLogsId(BaseModel):
    id: int = Field(...)
    batch_id: Optional[int]=None
    verifier_id: Optional[int]=None
    action: Optional[str]=None
    notes: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    name: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetSolarPlantsIdQueryParams(BaseModel):
    """Query parameter validation for get_solar_plants_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteSolarPlantsIdQueryParams(BaseModel):
    """Query parameter validation for delete_solar_plants_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteCreditBatchesIdQueryParams(BaseModel):
    """Query parameter validation for delete_credit_batches_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteGenerationDataIdQueryParams(BaseModel):
    """Query parameter validation for delete_generation_data_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteVerificationLogsIdQueryParams(BaseModel):
    """Query parameter validation for delete_verification_logs_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetVerificationLogsIdQueryParams(BaseModel):
    """Query parameter validation for get_verification_logs_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetGenerationDataIdQueryParams(BaseModel):
    """Query parameter validation for get_generation_data_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetCreditBatchesIdQueryParams(BaseModel):
    """Query parameter validation for get_credit_batches_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
