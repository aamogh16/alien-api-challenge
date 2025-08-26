from logging import exception

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from models import Base, AlienDB, DetailedAlien

# starting the database
DB_URL = "sqlite:///aliens.db"
engine = create_engine(DB_URL, echo=True)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def init_database():
    """
    Creating the database tables, if they haven't been created yet.
    """
    try:
        Base.metadata.create_all(bind=engine)
    except Exception as e:
        raise Exception(f"Database setup failed: {str(e)}")

"""
All methods that do database operations should use try, finally
structure to ensure that the session is always closed and there
is no leakage of resources.
"""

def clear_all_aliens():
    """
    Clears all aliens from database. Primarily will be used for the
    DELETE /api/aliens endpoint.
    """
    session = SessionLocal()
    try:
        session.query(AlienDB).delete()
        session.commit()
    except Exception as e:
        raise Exception(f"Failed to clear aliens: {str(e)}")
    finally:
        session.close()

def save_aliens(aliens_list: list):
    """
    Takes a list of DetailedAliens and inserts, then saves them to the database.
    Primarily used for the POST /api/aliens endpoint.
    """
    session = SessionLocal()
    try:
        for alien in aliens_list:
            alien_db = AlienDB(
                id=alien.id,
                first_name=alien.first_name,
                last_name=alien.last_name,
                profile_url=alien.profile_url,
                spd=alien.spd,
                type=alien.type,
                atk=alien.base_alien.atk,
                hp=alien.base_alien.hp
            )
            session.add(alien_db)
        session.commit()
    except Exception as e:
        raise Exception(f"Failed to save aliens: {str(e)}")
    finally:
        session.close()

def get_aliens_filters(filters: dict):
    """
    Takes a dictionary of filters and returns a list of aliens that match the filters.
    Primarily used for the GET /api/aliens endpoint.

    :param filters: Dictionary with requested filters. Used Dictionary because it was
    the simplest way to keep track of the filters and their values.
    """
    session = SessionLocal()
    try:
        query = session.query(AlienDB)

        # checking each filter
        if "spd_lte" in filters:
            query = query.filter(AlienDB.spd <= filters["spd_lte"]) # can optimize to approach with list of filters if it needs to be extensible.
        if "spd_gte" in filters:
            query = query.filter(AlienDB.spd >= filters["spd_gte"])
        if "atk_lte" in filters:
            query = query.filter(AlienDB.atk <= filters["atk_lte"])
        if "atk_gte" in filters:
            query = query.filter(AlienDB.atk >= filters["atk_gte"])
        if "hp_gte" in filters:
            query = query.filter(AlienDB.hp >= filters["hp_gte"])
        if "hp_lte" in filters:
            query = query.filter(AlienDB.hp <= filters["hp_lte"])
        if "type" in filters:
            query = query.filter(AlienDB.type == filters["type"])

        return query.all()
    except Exception as e:
        raise Exception(f"Failed to get aliens: {str(e)}")
    finally:
        session.close()

