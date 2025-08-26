from flask import Flask, request, jsonify
from models import DetailedAlien, AlienType, AlienDB
from database import init_database, clear_all_aliens, save_aliens, get_aliens_filters, SessionLocal

def make_routes(app: Flask): # added this after so the main page wouldn't be empty.
    @app.route('/', methods=['GET'])
    def home():
        return {
            "Message": "Welcome to the Alien API.",
            "Description": "This API is a challenge from GenerateNU. It has 4 endpoints, GET /healthcheck, GET /api/aliens, POST /api/aliens, and DELETE /api/aliens. Overall, this application serves as a database that can save properly formatted aliens, be able to retrieve them based on filters, and clear the database. The tech stack consists of Flask, SQLAlchemy, SQLite, Pydantic, and Pytest",
            "Author": "Amogh Athimamula"
        }

    @app.route('/healthcheck', methods=['GET'])
    def healthcheck():
        """
        Healthcheck endpoint, verifies that the server is working.
        """
        try:
            session = SessionLocal()
            session.query(AlienDB).count() # initially had just returning 200, but added functionality to check if the database is working properly.
            session.close()
            return {'status': 'active'}, 200
        except:
            return {'status': 'inactive'}, 503



    @app.route('/api/aliens', methods=['GET'])
    def get_aliens():
        """
        Getting aliens endpoint, stores filters in a dictionary, then
        sends the dictionary to the get_aliens_filters method which
        returns a list of AlienDB objects that match the filters. AlienDB
        objects must then be converted into a dictionary to send as a json.
        """
        try:
            filters = {}
            params = request.args
            if 'spd_lte' in params:
                filters['spd_lte'] = int(params['spd_lte']) # type casted after debugging
            if 'spd_gte' in params:
                filters['spd_gte'] = int(params['spd_gte'])
            if 'atk_lte' in params:
                filters['atk_lte'] = int(params['atk_lte'])
            if 'atk_gte' in params:
                filters['atk_gte'] = int(params['atk_gte'])
            if 'hp_gte' in params:
                filters['hp_gte'] = int(params['hp_gte'])
            if 'hp_lte' in params:
                filters['hp_lte'] = int(params['hp_lte'])
            if 'type' in params:
                filters['type'] = AlienType(params['type']) # messy with a lot of if statements, good enough for this but can optimize if more filters need to be added

            # getting list of AlienDB objects
            filtered_aliens = get_aliens_filters(filters)

            # converting AlienDB objects to list of dictionaries for json
            json_res_aliens = []
            for db_alien in filtered_aliens:
                dict = {
                    "base_alien": {
                        "atk" : db_alien.atk,
                        "hp" : db_alien.hp
                    },
                    'id' : db_alien.id,
                    "first_name" : db_alien.first_name,
                    "last_name" : db_alien.last_name,
                    "profile_url" : db_alien.profile_url,
                    "spd" : db_alien.spd,
                    "type" : db_alien.type.value
                }
                json_res_aliens.append(dict)
            return jsonify(json_res_aliens), 200
        except Exception as e:
            return {'error': str(e)}, 400


    @app.route('/api/aliens', methods=['POST'])
    def post_aliens():
        """
        Saving endpoint, takes the list of aliens, validates the data,
        then saves it to the database with the post_aliens method.
        """
        try:
            aliens_list = request.get_json()

            converted_aliens = []
            for alien_dict in aliens_list:
                alien = DetailedAlien(**alien_dict)
                converted_aliens.append(alien)

            save_aliens(converted_aliens)
            return '', 201
        except Exception as e:
            return {'error': str(e)}, 400


    @app.route('/api/aliens', methods=['DELETE'])
    def delete_aliens():
        """
        Delete endpoint, clears all aliens from database. Does
        not delete the tables/database itself, just the aliens.
        """
        clear_all_aliens()
        return "", 204

