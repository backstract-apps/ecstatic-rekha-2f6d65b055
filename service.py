from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


def convert_to_datetime(date_string):
    if date_string is None:
        return datetime.now()
    from fastapi import HTTPException

    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                raise HTTPException(
                    status_code=422,
                    detail=f"Improper format in datetime: {date_string}",
                )
    else:
        try:
            return datetime.strptime(date_string, "%Y-%m-%d")
        except ValueError:
            raise HTTPException(
                status_code=422, detail=f"Improper format in datetime: {date_string}"
            )


async def get_solar_plants(db: Session):

    query = db.query(models.SolarPlants)

    solar_plants_all = query.all()
    solar_plants_all = (
        [new_data.to_dict() for new_data in solar_plants_all]
        if solar_plants_all
        else solar_plants_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"solar_plants_all": solar_plants_all},
    }
    return res


async def get_solar_plants_id(db: Session, id: int):

    query = db.query(models.SolarPlants)
    query = query.filter(and_(models.SolarPlants.id == id))

    solar_plants_one = query.first()

    solar_plants_one = (
        (
            solar_plants_one.to_dict()
            if hasattr(solar_plants_one, "to_dict")
            else vars(solar_plants_one)
        )
        if solar_plants_one
        else solar_plants_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"solar_plants_one": solar_plants_one},
    }
    return res


async def get_users(db: Session):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": users_all},
    }
    return res


async def put_users_id(db: Session, raw_data: schemas.PutUsersId):
    id: int = raw_data.id
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    name: str = raw_data.name
    role: str = raw_data.role
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "role": role,
            "email": email,
            "created_at_dt": created_at_dt,
            "password_hash": password_hash,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()

        # db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_edited_record": users_edited_record},
    }
    return res


async def delete_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_deleted": users_deleted},
    }
    return res


async def post_solar_plants(db: Session, raw_data: schemas.PostSolarPlants):
    owner_id: int = raw_data.owner_id
    name: str = raw_data.name
    capacity_mw: float = raw_data.capacity_mw
    location_lat: float = raw_data.location_lat
    location_lon: float = raw_data.location_lon
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "name": name,
        "owner_id": owner_id,
        "capacity_mw": capacity_mw,
        "location_lat": location_lat,
        "location_lon": location_lon,
        "created_at_dt": created_at_dt,
    }
    new_solar_plants = models.SolarPlants(**record_to_be_added)
    db.add(new_solar_plants)
    db.commit()
    # db.refresh(new_solar_plants)
    solar_plants_inserted_record = new_solar_plants.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"solar_plants_inserted_record": solar_plants_inserted_record},
    }
    return res


async def put_solar_plants_id(db: Session, raw_data: schemas.PutSolarPlantsId):
    id: int = raw_data.id
    owner_id: int = raw_data.owner_id
    name: str = raw_data.name
    capacity_mw: float = raw_data.capacity_mw
    location_lat: float = raw_data.location_lat
    location_lon: float = raw_data.location_lon
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.SolarPlants)
    query = query.filter(and_(models.SolarPlants.id == id))
    solar_plants_edited_record = query.first()

    if solar_plants_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "owner_id": owner_id,
            "capacity_mw": capacity_mw,
            "location_lat": location_lat,
            "location_lon": location_lon,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(solar_plants_edited_record, key, value)

        db.commit()

        # db.refresh(solar_plants_edited_record)

        solar_plants_edited_record = (
            solar_plants_edited_record.to_dict()
            if hasattr(solar_plants_edited_record, "to_dict")
            else vars(solar_plants_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"solar_plants_edited_record": solar_plants_edited_record},
    }
    return res


async def delete_solar_plants_id(db: Session, id: int):

    query = db.query(models.SolarPlants)
    query = query.filter(and_(models.SolarPlants.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        solar_plants_deleted = record_to_delete.to_dict()
    else:
        solar_plants_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"solar_plants_deleted": solar_plants_deleted},
    }
    return res


async def get_credit_batches(db: Session):

    query = db.query(models.CreditBatches)

    credit_batches_all = query.all()
    credit_batches_all = (
        [new_data.to_dict() for new_data in credit_batches_all]
        if credit_batches_all
        else credit_batches_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"credit_batches_all": credit_batches_all},
    }
    return res


async def post_credit_batches(db: Session, raw_data: schemas.PostCreditBatches):
    plant_id: int = raw_data.plant_id
    credit_type: str = raw_data.credit_type
    quantity: int = raw_data.quantity
    status: str = raw_data.status
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "status": status,
        "plant_id": plant_id,
        "quantity": quantity,
        "credit_type": credit_type,
        "created_at_dt": created_at_dt,
    }
    new_credit_batches = models.CreditBatches(**record_to_be_added)
    db.add(new_credit_batches)
    db.commit()
    # db.refresh(new_credit_batches)
    credit_batches_inserted_record = new_credit_batches.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"credit_batches_inserted_record": credit_batches_inserted_record},
    }
    return res


async def put_credit_batches_id(db: Session, raw_data: schemas.PutCreditBatchesId):
    id: int = raw_data.id
    plant_id: int = raw_data.plant_id
    credit_type: str = raw_data.credit_type
    quantity: int = raw_data.quantity
    status: str = raw_data.status
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.CreditBatches)
    query = query.filter(and_(models.CreditBatches.id == id))
    credit_batches_edited_record = query.first()

    if credit_batches_edited_record:
        for key, value in {
            "id": id,
            "status": status,
            "plant_id": plant_id,
            "quantity": quantity,
            "credit_type": credit_type,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(credit_batches_edited_record, key, value)

        db.commit()

        # db.refresh(credit_batches_edited_record)

        credit_batches_edited_record = (
            credit_batches_edited_record.to_dict()
            if hasattr(credit_batches_edited_record, "to_dict")
            else vars(credit_batches_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"credit_batches_edited_record": credit_batches_edited_record},
    }
    return res


async def delete_credit_batches_id(db: Session, id: int):

    query = db.query(models.CreditBatches)
    query = query.filter(and_(models.CreditBatches.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        credit_batches_deleted = record_to_delete.to_dict()
    else:
        credit_batches_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"credit_batches_deleted": credit_batches_deleted},
    }
    return res


async def get_generation_data(db: Session):

    query = db.query(models.GenerationData)

    generation_data_all = query.all()
    generation_data_all = (
        [new_data.to_dict() for new_data in generation_data_all]
        if generation_data_all
        else generation_data_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"generation_data_all": generation_data_all},
    }
    return res


async def post_generation_data(db: Session, raw_data: schemas.PostGenerationData):
    plant_id: int = raw_data.plant_id
    timestamp_dt: str = convert_to_datetime(raw_data.timestamp_dt)
    mw_generated: float = raw_data.mw_generated
    irradiance: float = raw_data.irradiance
    temperature: float = raw_data.temperature

    record_to_be_added = {
        "plant_id": plant_id,
        "irradiance": irradiance,
        "temperature": temperature,
        "mw_generated": mw_generated,
        "timestamp_dt": timestamp_dt,
    }
    new_generation_data = models.GenerationData(**record_to_be_added)
    db.add(new_generation_data)
    db.commit()
    # db.refresh(new_generation_data)
    generation_data_inserted_record = new_generation_data.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"generation_data_inserted_record": generation_data_inserted_record},
    }
    return res


async def put_generation_data_id(db: Session, raw_data: schemas.PutGenerationDataId):
    id: int = raw_data.id
    plant_id: int = raw_data.plant_id
    timestamp_dt: str = convert_to_datetime(raw_data.timestamp_dt)
    mw_generated: float = raw_data.mw_generated
    irradiance: float = raw_data.irradiance
    temperature: float = raw_data.temperature

    query = db.query(models.GenerationData)
    query = query.filter(and_(models.GenerationData.id == id))
    generation_data_edited_record = query.first()

    if generation_data_edited_record:
        for key, value in {
            "id": id,
            "plant_id": plant_id,
            "irradiance": irradiance,
            "temperature": temperature,
            "mw_generated": mw_generated,
            "timestamp_dt": timestamp_dt,
        }.items():
            setattr(generation_data_edited_record, key, value)

        db.commit()

        # db.refresh(generation_data_edited_record)

        generation_data_edited_record = (
            generation_data_edited_record.to_dict()
            if hasattr(generation_data_edited_record, "to_dict")
            else vars(generation_data_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"generation_data_edited_record": generation_data_edited_record},
    }
    return res


async def delete_generation_data_id(db: Session, id: int):

    query = db.query(models.GenerationData)
    query = query.filter(and_(models.GenerationData.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        generation_data_deleted = record_to_delete.to_dict()
    else:
        generation_data_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"generation_data_deleted": generation_data_deleted},
    }
    return res


async def get_verification_logs(db: Session):

    query = db.query(models.VerificationLogs)

    verification_logs_all = query.all()
    verification_logs_all = (
        [new_data.to_dict() for new_data in verification_logs_all]
        if verification_logs_all
        else verification_logs_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"verification_logs_all": verification_logs_all},
    }
    return res


async def post_verification_logs(db: Session, raw_data: schemas.PostVerificationLogs):
    batch_id: int = raw_data.batch_id
    verifier_id: int = raw_data.verifier_id
    action: str = raw_data.action
    notes: str = raw_data.notes
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "notes": notes,
        "action": action,
        "batch_id": batch_id,
        "verifier_id": verifier_id,
        "created_at_dt": created_at_dt,
    }
    new_verification_logs = models.VerificationLogs(**record_to_be_added)
    db.add(new_verification_logs)
    db.commit()
    # db.refresh(new_verification_logs)
    verification_logs_inserted_record = new_verification_logs.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "verification_logs_inserted_record": verification_logs_inserted_record
        },
    }
    return res


async def put_verification_logs_id(
    db: Session, raw_data: schemas.PutVerificationLogsId
):
    id: int = raw_data.id
    batch_id: int = raw_data.batch_id
    verifier_id: int = raw_data.verifier_id
    action: str = raw_data.action
    notes: str = raw_data.notes
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.VerificationLogs)
    query = query.filter(and_(models.VerificationLogs.id == id))
    verification_logs_edited_record = query.first()

    if verification_logs_edited_record:
        for key, value in {
            "id": id,
            "notes": notes,
            "action": action,
            "batch_id": batch_id,
            "verifier_id": verifier_id,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(verification_logs_edited_record, key, value)

        db.commit()

        # db.refresh(verification_logs_edited_record)

        verification_logs_edited_record = (
            verification_logs_edited_record.to_dict()
            if hasattr(verification_logs_edited_record, "to_dict")
            else vars(verification_logs_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"verification_logs_edited_record": verification_logs_edited_record},
    }
    return res


async def delete_verification_logs_id(db: Session, id: int):

    query = db.query(models.VerificationLogs)
    query = query.filter(and_(models.VerificationLogs.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        verification_logs_deleted = record_to_delete.to_dict()
    else:
        verification_logs_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"verification_logs_deleted": verification_logs_deleted},
    }
    return res


async def get_verification_logs_id(db: Session, id: int):

    query = db.query(models.VerificationLogs)
    query = query.filter(and_(models.VerificationLogs.id == id))

    verification_logs_one = query.first()

    verification_logs_one = (
        (
            verification_logs_one.to_dict()
            if hasattr(verification_logs_one, "to_dict")
            else vars(verification_logs_one)
        )
        if verification_logs_one
        else verification_logs_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"verification_logs_one": verification_logs_one},
    }
    return res


async def get_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": users_one},
    }
    return res


async def post_users(db: Session, raw_data: schemas.PostUsers):
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    name: str = raw_data.name
    role: str = raw_data.role
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "name": name,
        "role": role,
        "email": email,
        "created_at_dt": created_at_dt,
        "password_hash": password_hash,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    # db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def get_generation_data_id(db: Session, id: int):

    query = db.query(models.GenerationData)
    query = query.filter(and_(models.GenerationData.id == id))

    generation_data_one = query.first()

    generation_data_one = (
        (
            generation_data_one.to_dict()
            if hasattr(generation_data_one, "to_dict")
            else vars(generation_data_one)
        )
        if generation_data_one
        else generation_data_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"generation_data_one": generation_data_one},
    }
    return res


async def get_credit_batches_id(db: Session, id: int):

    query = db.query(models.CreditBatches)
    query = query.filter(and_(models.CreditBatches.id == id))

    credit_batches_one = query.first()

    credit_batches_one = (
        (
            credit_batches_one.to_dict()
            if hasattr(credit_batches_one, "to_dict")
            else vars(credit_batches_one)
        )
        if credit_batches_one
        else credit_batches_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"credit_batches_one": credit_batches_one},
    }
    return res
