from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Users(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Profiles(BaseModel):
    user_id: Optional[Union[int, float]]=None
    full_name: Optional[str]=None
    phone: Optional[str]=None
    address: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadProfiles(BaseModel):
    user_id: Optional[Union[int, float]]=None
    full_name: Optional[str]=None
    phone: Optional[str]=None
    address: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Restaurants(BaseModel):
    owner_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    cuisine: Optional[str]=None
    address: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadRestaurants(BaseModel):
    owner_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    cuisine: Optional[str]=None
    address: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class MenuItems(BaseModel):
    restaurant_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    price: Optional[float]=None
    category: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadMenuItems(BaseModel):
    restaurant_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    price: Optional[float]=None
    category: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Orders(BaseModel):
    customer_id: Optional[Union[int, float]]=None
    restaurant_id: Optional[Union[int, float]]=None
    status: Optional[str]=None
    total_amount: Optional[float]=None
    created_at_dt: Optional[Any]=None


class ReadOrders(BaseModel):
    customer_id: Optional[Union[int, float]]=None
    restaurant_id: Optional[Union[int, float]]=None
    status: Optional[str]=None
    total_amount: Optional[float]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostMenuItems(BaseModel):
    restaurant_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    price: Optional[Any]=None
    category: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutMenuItemsId(BaseModel):
    id: Union[int, float] = Field(...)
    restaurant_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    price: Optional[Any]=None
    category: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostRestaurants(BaseModel):
    owner_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    cuisine: Optional[str]=None
    address: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutRestaurantsId(BaseModel):
    id: Union[int, float] = Field(...)
    owner_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    cuisine: Optional[str]=None
    address: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostOrders(BaseModel):
    customer_id: Optional[Union[int, float]]=None
    restaurant_id: Optional[Union[int, float]]=None
    status: Optional[str]=None
    total_amount: Optional[Any]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutOrdersId(BaseModel):
    id: Union[int, float] = Field(...)
    customer_id: Optional[Union[int, float]]=None
    restaurant_id: Optional[Union[int, float]]=None
    status: Optional[str]=None
    total_amount: Optional[Any]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostProfiles(BaseModel):
    user_id: Optional[Union[int, float]]=None
    full_name: Optional[str]=None
    phone: Optional[str]=None
    address: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutProfilesId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Optional[Union[int, float]]=None
    full_name: Optional[str]=None
    phone: Optional[str]=None
    address: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Union[int, float] = Field(...)
    email: Optional[str]=None
    password: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetMenuItemsIdQueryParams(BaseModel):
    """Query parameter validation for get_menu_items_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteMenuItemsIdQueryParams(BaseModel):
    """Query parameter validation for delete_menu_items_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetRestaurantsIdQueryParams(BaseModel):
    """Query parameter validation for get_restaurants_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteRestaurantsIdQueryParams(BaseModel):
    """Query parameter validation for delete_restaurants_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetOrdersIdQueryParams(BaseModel):
    """Query parameter validation for get_orders_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteOrdersIdQueryParams(BaseModel):
    """Query parameter validation for delete_orders_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetProfilesIdQueryParams(BaseModel):
    """Query parameter validation for get_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteProfilesIdQueryParams(BaseModel):
    """Query parameter validation for delete_profiles_id"""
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
