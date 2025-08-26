import pytest
import requests

from models import AlienType

TEST_URL = "http://localhost:8000"


class TestAPI:
    """
    Class to test all API endpoints and methods in this project.
    """

    aliens_list = [
        {
            "base_alien": {
                "atk": 2,
                "hp": 3
            },
            "first_name": "Amogh",
            "id": "10",
            "last_name": "Athimamula",
            "profile_url": "linkedin.com/in/amoghathimamula",
            "spd": 10,
            "type": "Boss"
        },
        {
            "base_alien": {
                "atk": 1,
                "hp": 1
            },
            "first_name": "Abhi",
            "id": "11",
            "last_name": "Thati",
            "profile_url": "linkedin.com/in/abhithati",
            "spd": 2,
            "type": "Regular"
        },
        {
            "base_alien": {
                "atk": 3,
                "hp": 3
            },
            "first_name": "Shivam",
            "id": "12",
            "last_name": "Dave",
            "profile_url": "linkedin.com/in/shivamdave",
            "spd": 50,
            "type": "Elite"
        }
    ]

    def setup_method(self):
        """
        Preps database for each test. Also tests the DELETE endpoint.
        """
        requests.delete(f"{TEST_URL}/api/aliens")

    def test_healthcheck(self):
        """
        Checks if the healthcheck endpoint is returning the correct
        status code/response.
        """
        res = requests.get(f"{TEST_URL}/healthcheck")
        assert res.status_code == 200
        assert res.json()['status'] == 'active'

    def test_post_aliens_success(self):
        """
        Checks if the POST endpoint is working properly with valid data.
        """

        res = requests.post(f"{TEST_URL}/api/aliens", json=self.aliens_list,
                            headers={"Content-Type": "application/json"})
        assert res.status_code == 201

    def test_post_aliens_failure(self):
        """
        Checks that POST endpoint will not accept invalid data, and return HTTPS 400
        """
        bad_data = [
            {
                "base_alien": {
                    "atk": 1,
                    "spd": 1
                },
                "first_name": "Abhi",
                "id": "11",
                "lastName": "Thati", # purposefully changed to camelCase to see if it will get posted
                "profile_url": "linkedin.com/in/abhithati",
                "spd": 2,
                "type": "REGULAR" # purposefully did all caps because Enum is case-sensitive with pydantic
            }
        ]
        res = requests.post(f"{TEST_URL}/api/aliens", json=bad_data,
                            headers={"Content-Type": "application/json"})
        assert res.status_code == 400

    def test_get_aliens_empty(self):
        """
        Checks that the GET endpoint returns an empty list if no aliens are in the database.
        """
        res = requests.get(f"{TEST_URL}/api/aliens")
        assert res.status_code == 200
        assert res.json() == []

    def test_get_aliens_success(self):
        """
        Checks that the GET endpoint returns the aliens that are in the database, after
        a POST request.
        """
        requests.post(f"{TEST_URL}/api/aliens", json=self.aliens_list,
                            headers={"Content-Type": "application/json"})
        res = requests.get(f"{TEST_URL}/api/aliens")
        assert res.status_code == 200
        assert res.json() == self.aliens_list

    def test_delete_aliens(self):
        """
        Checks that the DELETE endpoint clears all aliens from the database.
        """
        requests.post(f"{TEST_URL}/api/aliens", json=self.aliens_list,
                      headers={"Content-Type": "application/json"}) # adding aliens
        assert len(requests.get(f"{TEST_URL}/api/aliens").json()) == 3 # checking 3 aliens are in
        requests.delete(f"{TEST_URL}/api/aliens") # deleting aliens
        assert len(requests.get(f"{TEST_URL}/api/aliens").json()) == 0 # checking 0 aliens are in

    def test_get_aliens_spd_lte_filter(self):
        """
        Checks that the GET endpoint returns aliens correctly with spd_lte filter.
        """
        requests.post(f"{TEST_URL}/api/aliens", json=self.aliens_list,
                      headers={"Content-Type": "application/json"})

        res = requests.get(f"{TEST_URL}/api/aliens?spd_lte=2")
        assert res.status_code == 200
        assert len(res.json()) == 1
        assert res.json()[0]['spd'] == 2

    def test_get_aliens_spd_gte_filter(self):
        """
        Checks that the GET endpoint returns aliens correctly with spd_gte filter.
        """
        requests.post(f"{TEST_URL}/api/aliens", json=self.aliens_list,
                      headers={"Content-Type": "application/json"})

        res = requests.get(f"{TEST_URL}/api/aliens?spd_gte=50")
        assert res.status_code == 200
        assert len(res.json()) == 1
        assert res.json()[0]['spd'] == 50

    def test_get_aliens_atk_lte_filter(self):
        """
        Checks that the GET endpoint returns aliens correctly with spd_gte filter.
        """
        requests.post(f"{TEST_URL}/api/aliens", json=self.aliens_list,
                      headers={"Content-Type": "application/json"})

        res = requests.get(f"{TEST_URL}/api/aliens?atk_lte=2")
        assert res.status_code == 200
        assert len(res.json()) == 2
        assert res.json()[0]['base_alien']['atk'] == 2
        assert res.json()[1]['base_alien']['atk'] == 1

    def test_get_aliens_atk_gte_filter(self):
        """
        Checks that the GET endpoint returns aliens correctly with spd_gte filter.
        """
        requests.post(f"{TEST_URL}/api/aliens", json=self.aliens_list,
                      headers={"Content-Type": "application/json"})

        res = requests.get(f"{TEST_URL}/api/aliens?atk_gte=2")
        assert res.status_code == 200
        assert len(res.json()) == 2
        assert res.json()[0]['base_alien']['atk'] == 2
        assert res.json()[1]['base_alien']['atk'] == 3

    def test_get_aliens_hp_lte_filter(self):
        """
        Checks that the GET endpoint returns aliens correctly with spd_gte filter.
        """
        requests.post(f"{TEST_URL}/api/aliens", json=self.aliens_list,
                      headers={"Content-Type": "application/json"})

        res = requests.get(f"{TEST_URL}/api/aliens?hp_lte=2")
        assert res.status_code == 200
        assert len(res.json()) == 1
        assert res.json()[0]['base_alien']['hp'] == 1


    def test_get_aliens_hp_gte_filter(self):
        """
        Checks that the GET endpoint returns aliens correctly with hp_gte filter.
        """
        requests.post(f"{TEST_URL}/api/aliens", json=self.aliens_list,
                      headers={"Content-Type": "application/json"})

        res = requests.get(f"{TEST_URL}/api/aliens?hp_gte=2")
        assert res.status_code == 200
        assert len(res.json()) == 2
        assert res.json()[0]['base_alien']['hp'] == 3
        assert res.json()[1]['base_alien']['hp'] == 3

    def test_get_aliens_type_filter(self):
        """
        Checks that the GET endpoint returns aliens correctly with spd_gte filter.
        """
        requests.post(f"{TEST_URL}/api/aliens", json=self.aliens_list,
                      headers={"Content-Type": "application/json"})

        res = requests.get(f"{TEST_URL}/api/aliens?type=Boss")
        assert res.status_code == 200
        assert len(res.json()) == 1
        assert res.json()[0]['type'] == AlienType.BOSS.value


    def test_get_aliens_multiple_filters(self):
        """
        Checks that the GET endpoint returns aliens correctly with multiple filters.
        """
        requests.post(f"{TEST_URL}/api/aliens", json=self.aliens_list,
                      headers={"Content-Type": "application/json"})

        res = requests.get(f"{TEST_URL}/api/aliens?atk_gte=3&spd_gte=10")
        assert res.status_code == 200
        assert len(res.json()) == 1
        assert res.json()[0]['base_alien']['atk'] == 3
        assert res.json()[0]['spd'] == 50