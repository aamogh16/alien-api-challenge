from pydantic import BaseModel, field_validator
from sqlalchemy import Column, Integer, String, Enum as SQLEnum
from sqlalchemy.orm import declarative_base
from enum import Enum

# starting our database
Base = declarative_base()

class AlienType(str, Enum): # had to add str for proper json conversion
    """
    Represents different types of aliens.
    """
    REGULAR = "Regular"
    ELITE = "Elite"
    BOSS = "Boss"

class BaseAlien(BaseModel):
    """
    Represents a base alien model with attributes for attack and health points.

    This class creates a base model for aliens. It defines attributes for
    attack and health points, and makes sure that they are within the specified
    range.

    :ivar atk: Attack points of the alien. Must be within the range 1 to 3.
    :type atk: int
    :ivar hp: Health points of the alien. Must be within the range 1 to 3.
    :type hp: int
    """
    atk : int
    hp : int

    @field_validator('atk', 'hp')
    @classmethod
    # makes sure instance is constructed properly
    def check_in_range(cls, v):
        if not 0 < v <= 3:
            raise ValueError("Attack and HP must be between 1 and 3")
        return v

class DetailedAlien(BaseModel):
    """
    Represents a detailed alien object with extended information.

    This class is used to provide a detailed representation of an alien, including
    basic details inherited from `BaseAlien` alongside additional attributes such
    as name, ID, profile URL, speed, and type.

    :ivar base_alien: The base alien object that this detailed alien is built upon.
    :type base_alien: BaseAlien
    :ivar first_name: The first name of the alien.
    :type first_name: str
    :ivar id: The unique identifier of the alien.
    :type id: str
    :ivar last_name: The last name (surname) of the alien.
    :type last_name: str
    :ivar profile_url: The profile URL of the alien, typically linking to more
        information or a resource.
    :type profile_url: str
    :ivar spd: The speed attribute of the alien.
    :type spd: int
    :ivar type: The type of the alien, as represented by an `AlienType` enum.
    :type type: AlienType
    """
    base_alien : BaseAlien
    first_name : str
    id : str
    last_name : str
    profile_url : str
    spd : int
    type : AlienType


class AlienDB(Base):
    """
    Database ORM model to store aliens. Fields are set as not nullable to ensure
    that all fields are provided. BaseAlien's fields are flattened.
    """
    __tablename__ = "aliens"
    id = Column(String, primary_key=True)
    first_name = Column(String, nullable=False)
    last_name = Column(String, nullable=False)
    profile_url = Column(String, nullable=False)
    spd = Column(Integer, nullable=False)
    type = Column(SQLEnum(AlienType), nullable=False) # had to change to SQLEnum from enum
    atk = Column(Integer, nullable=False)
    hp = Column(Integer, nullable=False)
