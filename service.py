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


async def get_albums_id(db: Session, id: int):

    query = db.query(models.Albums)
    query = query.filter(and_(models.Albums.id == id))

    albums_one = query.first()

    albums_one = (
        (albums_one.to_dict() if hasattr(albums_one, "to_dict") else vars(albums_one))
        if albums_one
        else albums_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"albums_one": albums_one},
    }
    return res


async def get_albums(db: Session):

    query = db.query(models.Albums)

    albums_all = query.all()
    albums_all = (
        [new_data.to_dict() for new_data in albums_all] if albums_all else albums_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"albums_all": albums_all},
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


async def get_album_participants(db: Session):

    query = db.query(models.AlbumParticipants)

    album_participants_all = query.all()
    album_participants_all = (
        [new_data.to_dict() for new_data in album_participants_all]
        if album_participants_all
        else album_participants_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"album_participants_all": album_participants_all},
    }
    return res


async def get_media(db: Session):

    query = db.query(models.Media)

    media_all = query.all()
    media_all = (
        [new_data.to_dict() for new_data in media_all] if media_all else media_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"media_all": media_all},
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


async def get_media_id(db: Session, id: int):

    query = db.query(models.Media)
    query = query.filter(and_(models.Media.id == id))

    media_one = query.first()

    media_one = (
        (media_one.to_dict() if hasattr(media_one, "to_dict") else vars(media_one))
        if media_one
        else media_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"media_one": media_one},
    }
    return res


async def get_album_participants_user_id(db: Session, user_id: int):

    query = db.query(models.AlbumParticipants)
    query = query.filter(and_(models.AlbumParticipants.user_id == user_id))

    album_participants_one = query.first()

    album_participants_one = (
        (
            album_participants_one.to_dict()
            if hasattr(album_participants_one, "to_dict")
            else vars(album_participants_one)
        )
        if album_participants_one
        else album_participants_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"album_participants_one": album_participants_one},
    }
    return res


async def post_albums(db: Session, raw_data: schemas.PostAlbums):
    host_user_id: int = raw_data.host_user_id
    title: str = raw_data.title
    access_code: str = raw_data.access_code
    event_date_dt: datetime.date = convert_to_datetime(raw_data.event_date_dt)
    download_permission: str = raw_data.download_permission

    record_to_be_added = {
        "title": title,
        "access_code": access_code,
        "host_user_id": host_user_id,
        "event_date_dt": event_date_dt,
        "download_permission": download_permission,
    }
    new_albums = models.Albums(**record_to_be_added)
    db.add(new_albums)
    db.commit()
    # db.refresh(new_albums)
    albums_inserted_record = new_albums.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"albums_inserted_record": albums_inserted_record},
    }
    return res


async def post_users(db: Session, raw_data: schemas.PostUsers):
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    full_name: str = raw_data.full_name
    is_host: int = raw_data.is_host
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "email": email,
        "is_host": is_host,
        "full_name": full_name,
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


async def put_media_id(db: Session, raw_data: schemas.PutMediaId):
    id: int = raw_data.id
    album_id: int = raw_data.album_id
    uploader_id: int = raw_data.uploader_id
    file_url: str = raw_data.file_url
    media_type: str = raw_data.media_type
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Media)
    query = query.filter(and_(models.Media.id == id))
    media_edited_record = query.first()

    if media_edited_record:
        for key, value in {
            "id": id,
            "album_id": album_id,
            "file_url": file_url,
            "media_type": media_type,
            "uploader_id": uploader_id,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(media_edited_record, key, value)

        db.commit()

        # db.refresh(media_edited_record)

        media_edited_record = (
            media_edited_record.to_dict()
            if hasattr(media_edited_record, "to_dict")
            else vars(media_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"media_edited_record": media_edited_record},
    }
    return res


async def post_album_participants(db: Session, raw_data: schemas.PostAlbumParticipants):
    user_id: int = raw_data.user_id
    album_id: int = raw_data.album_id
    joined_at_dt: str = convert_to_datetime(raw_data.joined_at_dt)

    record_to_be_added = {
        "user_id": user_id,
        "album_id": album_id,
        "joined_at_dt": joined_at_dt,
    }
    new_album_participants = models.AlbumParticipants(**record_to_be_added)
    db.add(new_album_participants)
    db.commit()
    # db.refresh(new_album_participants)
    album_participants_inserted_record = new_album_participants.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "album_participants_inserted_record": album_participants_inserted_record
        },
    }
    return res


async def post_media(db: Session, raw_data: schemas.PostMedia):
    album_id: int = raw_data.album_id
    uploader_id: int = raw_data.uploader_id
    file_url: str = raw_data.file_url
    media_type: str = raw_data.media_type
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "album_id": album_id,
        "file_url": file_url,
        "media_type": media_type,
        "uploader_id": uploader_id,
        "created_at_dt": created_at_dt,
    }
    new_media = models.Media(**record_to_be_added)
    db.add(new_media)
    db.commit()
    # db.refresh(new_media)
    media_inserted_record = new_media.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"media_inserted_record": media_inserted_record},
    }
    return res


async def put_users_id(db: Session, raw_data: schemas.PutUsersId):
    id: int = raw_data.id
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    full_name: str = raw_data.full_name
    is_host: int = raw_data.is_host
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "is_host": is_host,
            "full_name": full_name,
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


async def put_albums_id(db: Session, raw_data: schemas.PutAlbumsId):
    id: int = raw_data.id
    host_user_id: int = raw_data.host_user_id
    title: str = raw_data.title
    access_code: str = raw_data.access_code
    event_date_dt: datetime.date = convert_to_datetime(raw_data.event_date_dt)
    download_permission: str = raw_data.download_permission

    query = db.query(models.Albums)
    query = query.filter(and_(models.Albums.id == id))
    albums_edited_record = query.first()

    if albums_edited_record:
        for key, value in {
            "id": id,
            "title": title,
            "access_code": access_code,
            "host_user_id": host_user_id,
            "event_date_dt": event_date_dt,
            "download_permission": download_permission,
        }.items():
            setattr(albums_edited_record, key, value)

        db.commit()

        # db.refresh(albums_edited_record)

        albums_edited_record = (
            albums_edited_record.to_dict()
            if hasattr(albums_edited_record, "to_dict")
            else vars(albums_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"albums_edited_record": albums_edited_record},
    }
    return res


async def put_album_participants_user_id(
    db: Session, raw_data: schemas.PutAlbumParticipantsUserId
):
    user_id: int = raw_data.user_id
    album_id: int = raw_data.album_id
    joined_at_dt: str = convert_to_datetime(raw_data.joined_at_dt)

    query = db.query(models.AlbumParticipants)
    query = query.filter(and_(models.AlbumParticipants.user_id == user_id))
    album_participants_edited_record = query.first()

    if album_participants_edited_record:
        for key, value in {
            "user_id": user_id,
            "album_id": album_id,
            "joined_at_dt": joined_at_dt,
        }.items():
            setattr(album_participants_edited_record, key, value)

        db.commit()

        # db.refresh(album_participants_edited_record)

        album_participants_edited_record = (
            album_participants_edited_record.to_dict()
            if hasattr(album_participants_edited_record, "to_dict")
            else vars(album_participants_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"album_participants_edited_record": album_participants_edited_record},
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


async def delete_media_id(db: Session, id: int):

    query = db.query(models.Media)
    query = query.filter(and_(models.Media.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        media_deleted = record_to_delete.to_dict()
    else:
        media_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"media_deleted": media_deleted},
    }
    return res


async def delete_albums_id(db: Session, id: int):

    query = db.query(models.Albums)
    query = query.filter(and_(models.Albums.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        albums_deleted = record_to_delete.to_dict()
    else:
        albums_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"albums_deleted": albums_deleted},
    }
    return res


async def delete_album_participants_user_id(db: Session, user_id: int):

    query = db.query(models.AlbumParticipants)
    query = query.filter(and_(models.AlbumParticipants.user_id == user_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        album_participants_deleted = record_to_delete.to_dict()
    else:
        album_participants_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"album_participants_deleted": album_participants_deleted},
    }
    return res
