from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class GenerationVersions(BaseModel):
    project_id: int
    version_number: Optional[Union[int, float]]=None
    prompt_snapshot: Optional[str]=None
    generated_output: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadGenerationVersions(BaseModel):
    project_id: int
    version_number: Optional[Union[int, float]]=None
    prompt_snapshot: Optional[str]=None
    generated_output: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Projects(BaseModel):
    user_id: int
    title: str
    description: Optional[str]=None
    app_type: Optional[str]=None
    status: Optional[str]=None
    published_url: Optional[str]=None
    thumbnail_url: Optional[str]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadProjects(BaseModel):
    user_id: int
    title: str
    description: Optional[str]=None
    app_type: Optional[str]=None
    status: Optional[str]=None
    published_url: Optional[str]=None
    thumbnail_url: Optional[str]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class PromptTemplates(BaseModel):
    title: str
    category: str
    description: Optional[str]=None
    template_prompt_text: str
    thumbnail_url: Optional[str]=None
    is_featured: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None


class ReadPromptTemplates(BaseModel):
    title: str
    category: str
    description: Optional[str]=None
    template_prompt_text: str
    thumbnail_url: Optional[str]=None
    is_featured: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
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




class PostPromptTemplates(BaseModel):
    title: str = Field(..., max_length=255)
    category: str = Field(..., max_length=50)
    description: Optional[str]=None
    template_prompt_text: str = Field(..., max_length=100)
    thumbnail_url: Optional[str]=None
    is_featured: Optional[Union[int, float]]=None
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



class PostPlatformAuthPackageMaysonAuthUserLogin(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PutPromptTemplatesId(BaseModel):
    id: str = Field(..., max_length=100)
    title: str = Field(..., max_length=255)
    category: str = Field(..., max_length=50)
    description: Optional[str]=None
    template_prompt_text: str = Field(..., max_length=100)
    thumbnail_url: Optional[str]=None
    is_featured: Optional[int]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostGenerationVersions(BaseModel):
    project_id: int = Field(...)
    version_number: Optional[int]=None
    prompt_snapshot: Optional[str]=None
    generated_output: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutGenerationVersionsId(BaseModel):
    id: str = Field(..., max_length=100)
    project_id: int = Field(...)
    version_number: Optional[int]=None
    prompt_snapshot: Optional[str]=None
    generated_output: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostProjects(BaseModel):
    user_id: int = Field(...)
    title: str = Field(..., max_length=255)
    description: Optional[str]=None
    app_type: Optional[str]=None
    status: Optional[str]=None
    published_url: Optional[str]=None
    thumbnail_url: Optional[str]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutProjectsId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Union[int, float] = Field(...)
    title: str = Field(..., max_length=255)
    description: Optional[str]=None
    app_type: Optional[str]=None
    status: Optional[str]=None
    published_url: Optional[str]=None
    thumbnail_url: Optional[str]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserRegister(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetPromptTemplatesIdQueryParams(BaseModel):
    """Query parameter validation for get_prompt_templates_id"""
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


class DeletePromptTemplatesIdQueryParams(BaseModel):
    """Query parameter validation for delete_prompt_templates_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetGenerationVersionsIdQueryParams(BaseModel):
    """Query parameter validation for get_generation_versions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteGenerationVersionsIdQueryParams(BaseModel):
    """Query parameter validation for delete_generation_versions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetProjectsIdQueryParams(BaseModel):
    """Query parameter validation for get_projects_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteProjectsIdQueryParams(BaseModel):
    """Query parameter validation for delete_projects_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
