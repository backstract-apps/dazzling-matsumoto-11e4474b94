from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Conversations(BaseModel):
    user_id: Optional[Union[int, float]]=None
    title: str
    is_archived: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadConversations(BaseModel):
    user_id: Optional[Union[int, float]]=None
    title: str
    is_archived: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Messages(BaseModel):
    conversation_id: Optional[Union[int, float]]=None
    role: str
    content: str
    is_bookmarked: Optional[Union[int, float]]=None
    rating: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None


class ReadMessages(BaseModel):
    conversation_id: Optional[Union[int, float]]=None
    role: str
    content: str
    is_bookmarked: Optional[Union[int, float]]=None
    rating: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class PromptTemplates(BaseModel):
    user_id: Optional[Union[int, float]]=None
    title: str
    description: Optional[str]=None
    prompt_text: str
    category: Optional[str]=None
    is_public: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None


class ReadPromptTemplates(BaseModel):
    user_id: Optional[Union[int, float]]=None
    title: str
    description: Optional[str]=None
    prompt_text: str
    category: Optional[str]=None
    is_public: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class UserProfiles(BaseModel):
    user_id: Optional[Union[int, float]]=None
    display_name: Optional[str]=None
    avatar_url: Optional[str]=None
    preferred_tone: Optional[str]=None
    preferred_verbosity: Optional[str]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadUserProfiles(BaseModel):
    user_id: Optional[Union[int, float]]=None
    display_name: Optional[str]=None
    avatar_url: Optional[str]=None
    preferred_tone: Optional[str]=None
    preferred_verbosity: Optional[str]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class UserSettings(BaseModel):
    user_id: Optional[Union[int, float]]=None
    theme: Optional[str]=None
    tone: Optional[str]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadUserSettings(BaseModel):
    user_id: Optional[Union[int, float]]=None
    theme: Optional[str]=None
    tone: Optional[str]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Users(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostPlatformAuthPackageMaysonAuthUserLogin(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PutUserSettingsId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Optional[int]=None
    theme: Optional[str]=None
    tone: Optional[str]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUserSettings(BaseModel):
    user_id: Optional[int]=None
    theme: Optional[str]=None
    tone: Optional[str]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPromptTemplates(BaseModel):
    user_id: Optional[int]=None
    title: str = Field(..., max_length=255)
    description: Optional[str]=None
    prompt_text: str = Field(..., max_length=100)
    category: Optional[str]=None
    is_public: Optional[int]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutPromptTemplatesId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Optional[int]=None
    title: str = Field(..., max_length=255)
    description: Optional[str]=None
    prompt_text: str = Field(..., max_length=100)
    category: Optional[str]=None
    is_public: Optional[int]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUserProfiles(BaseModel):
    user_id: Optional[int]=None
    display_name: Optional[str]=None
    avatar_url: Optional[str]=None
    preferred_tone: Optional[str]=None
    preferred_verbosity: Optional[str]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUserProfilesId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Optional[int]=None
    display_name: Optional[str]=None
    avatar_url: Optional[str]=None
    preferred_tone: Optional[str]=None
    preferred_verbosity: Optional[str]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostConversations(BaseModel):
    user_id: Optional[int]=None
    title: str = Field(..., max_length=255)
    is_archived: Optional[int]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutConversationsId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Optional[int]=None
    title: str = Field(..., max_length=255)
    is_archived: Optional[int]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostMessages(BaseModel):
    conversation_id: Optional[int]=None
    role: str = Field(..., max_length=20)
    content: str = Field(..., max_length=100)
    is_bookmarked: Optional[int]=None
    rating: Optional[int]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutMessagesId(BaseModel):
    id: str = Field(..., max_length=100)
    conversation_id: Optional[int]=None
    role: str = Field(..., max_length=20)
    content: str = Field(..., max_length=100)
    is_bookmarked: Optional[int]=None
    rating: Optional[int]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: str = Field(..., max_length=100)
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserRegister(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class DeleteUserSettingsIdQueryParams(BaseModel):
    """Query parameter validation for delete_user_settings_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUserSettingsIdQueryParams(BaseModel):
    """Query parameter validation for get_user_settings_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetPromptTemplatesIdQueryParams(BaseModel):
    """Query parameter validation for get_prompt_templates_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeletePromptTemplatesIdQueryParams(BaseModel):
    """Query parameter validation for delete_prompt_templates_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUserProfilesIdQueryParams(BaseModel):
    """Query parameter validation for get_user_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUserProfilesIdQueryParams(BaseModel):
    """Query parameter validation for delete_user_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetConversationsIdQueryParams(BaseModel):
    """Query parameter validation for get_conversations_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteConversationsIdQueryParams(BaseModel):
    """Query parameter validation for delete_conversations_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetMessagesIdQueryParams(BaseModel):
    """Query parameter validation for get_messages_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteMessagesIdQueryParams(BaseModel):
    """Query parameter validation for delete_messages_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
