from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Users(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    full_name: Optional[str]=None
    is_host: Optional[int]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    full_name: Optional[str]=None
    is_host: Optional[int]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Albums(BaseModel):
    host_user_id: Optional[int]=None
    title: Optional[str]=None
    access_code: Optional[str]=None
    event_date_dt: Optional[datetime.date]=None
    download_permission: Optional[str]=None


class ReadAlbums(BaseModel):
    host_user_id: Optional[int]=None
    title: Optional[str]=None
    access_code: Optional[str]=None
    event_date_dt: Optional[datetime.date]=None
    download_permission: Optional[str]=None
    class Config:
        from_attributes = True


class Media(BaseModel):
    album_id: Optional[int]=None
    uploader_id: Optional[int]=None
    file_url: Optional[str]=None
    media_type: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadMedia(BaseModel):
    album_id: Optional[int]=None
    uploader_id: Optional[int]=None
    file_url: Optional[str]=None
    media_type: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class AlbumParticipants(BaseModel):
    user_id: int
    album_id: int
    joined_at_dt: Optional[Any]=None


class ReadAlbumParticipants(BaseModel):
    user_id: int
    album_id: int
    joined_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostAlbums(BaseModel):
    host_user_id: Optional[int]=None
    title: Optional[str]=None
    access_code: Optional[str]=None
    event_date_dt: Optional[Any]=None
    download_permission: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    full_name: Optional[str]=None
    is_host: Optional[int]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutMediaId(BaseModel):
    id: int = Field(...)
    album_id: Optional[int]=None
    uploader_id: Optional[int]=None
    file_url: Optional[str]=None
    media_type: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostAlbumParticipants(BaseModel):
    user_id: int = Field(...)
    album_id: int = Field(...)
    joined_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostMedia(BaseModel):
    album_id: Optional[int]=None
    uploader_id: Optional[int]=None
    file_url: Optional[str]=None
    media_type: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: int = Field(...)
    email: Optional[str]=None
    password_hash: Optional[str]=None
    full_name: Optional[str]=None
    is_host: Optional[int]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutAlbumsId(BaseModel):
    id: int = Field(...)
    host_user_id: Optional[int]=None
    title: Optional[str]=None
    access_code: Optional[str]=None
    event_date_dt: Optional[Any]=None
    download_permission: Optional[str]=None

    class Config:
        from_attributes = True



class PutAlbumParticipantsUserId(BaseModel):
    user_id: int = Field(...)
    album_id: int = Field(...)
    joined_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetAlbumsIdQueryParams(BaseModel):
    """Query parameter validation for get_albums_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetMediaIdQueryParams(BaseModel):
    """Query parameter validation for get_media_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetAlbumParticipantsUserIdQueryParams(BaseModel):
    """Query parameter validation for get_album_participants_user_id"""
    user_id: int = Field(..., ge=1, description="User Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteMediaIdQueryParams(BaseModel):
    """Query parameter validation for delete_media_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteAlbumsIdQueryParams(BaseModel):
    """Query parameter validation for delete_albums_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteAlbumParticipantsUserIdQueryParams(BaseModel):
    """Query parameter validation for delete_album_participants_user_id"""
    user_id: int = Field(..., ge=1, description="User Id")

    class Config:
        populate_by_name = True
