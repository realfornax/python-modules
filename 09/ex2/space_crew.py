from pydantic import BaseModel, Field, \
    ValidationError, model_validator
from datetime import datetime
from enum import Enum


class Rank(Enum):
    CADET = "cadet",
    OFFICER = "officier",
    LIEUTENANT = "lieutenant",
    CAPITAN = "capitan",
    COMMANDER = "commander",


class CrewMember(BaseModel):
    member_id: str = Field(min_length=3, max_lenght=10)
    