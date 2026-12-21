import threading

import pytest
from fastapi.testclient import TestClient

from roombooker import api
from roombooker.api import create_app

NAME_REQUIRED = "Room name is required."
CAPACITY_BAD = "Capacity must be a whole number from 1 to 2147483647."


@pytest.fixture
def client(monkeypatch, tmp_path):
    monkeypatch.setenv("DATABASE_URL", f"sqlite:///{tmp_path / 'api.db'}")
    with TestClient(create_app()) as test_client:  # the context runs the start-up step
        yield test_client


def test_blank_or_missing_name_is_refused_with_400(client):
    for body in [
        {"name": "", "capacity": 8},
        {"name": "   ", "capacity": 8},
        {"capacity": 8},
        {"name": 7, "capacity": 8},
    ]:
        response = client.post("/api/v1/rooms", json=body)
        assert response.status_code == 400, body
        assert response.json() == {"detail": NAME_REQUIRED}
    assert client.get("/api/v1/rooms").json() == []


def test_bad_capacity_is_refused_with_400_and_nothing_is_saved(client):
    for capacity in [0, -3, 8.5, "8", True, None, 2147483648]:
        response = client.post("/api/v1/rooms", json={"name": "Orchid", "capacity": capacity})
        assert response.status_code == 400, capacity
        assert response.json() == {"detail": CAPACITY_BAD}
    response = client.post("/api/v1/rooms", json={"name": "Orchid"})
    assert response.status_code == 400
    assert response.json() == {"detail": CAPACITY_BAD}
    assert client.get("/api/v1/rooms").json() == []


def test_create_answers_201_and_the_room_is_listed_trimmed(client):
    response = client.post("/api/v1/rooms", json={"name": "  Orchid ", "capacity": 8})
    assert response.status_code == 201
    room = response.json()
    assert room["name"] == "Orchid" and room["capacity"] == 8 and isinstance(room["id"], int)
    listed = client.get("/api/v1/rooms")
    assert listed.status_code == 200
    assert listed.json() == [room]


def test_second_room_with_the_same_name_ignoring_capitals_is_409(client):
    client.post("/api/v1/rooms", json={"name": "Orchid", "capacity": 8})
    response = client.post("/api/v1/rooms", json={"name": " orchid ", "capacity": 4})
    assert response.status_code == 409
    assert response.json() == {"detail": 'A room named "orchid" already exists.'}
    assert len(client.get("/api/v1/rooms").json()) == 1


def test_list_is_empty_when_there_are_no_rooms_and_holds_all_25(client):
    assert client.get("/api/v1/rooms").json() == []
    for number in range(25):
        assert client.post("/api/v1/rooms", json={"name": f"Room {number:02}", "capacity": 2})
    assert len(client.get("/api/v1/rooms").json()) == 25


def test_broken_x_user_header_does_not_change_the_room_routes(client):
    response = client.get("/api/v1/rooms", headers={"X-User": "%E4%"})
    assert response.status_code == 200
    response = client.post(
        "/api/v1/rooms", json={"name": "Lily", "capacity": 3}, headers={"X-User": "%E4%"}
    )
    assert response.status_code == 201


def test_x_user_reader_decodes_percent_encoding_and_treats_malformed_as_no_name():
    assert api.read_user("Zo%C3%AB%20Li") == "Zoë Li"
    assert api.read_user("Ann") == "Ann"
    assert api.read_user("%E4%") is None
    assert api.read_user("   ") is None
    assert api.read_user(None) is None


def test_two_simultaneous_creates_of_the_same_name_save_one(client):
    statuses = []
    barrier = threading.Barrier(2)

    def post():
        barrier.wait()
        statuses.append(
            client.post("/api/v1/rooms", json={"name": "Maple", "capacity": 6}).status_code
        )

    threads = [threading.Thread(target=post) for _ in range(2)]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join()
    assert sorted(statuses) == [201, 409]
    assert len(client.get("/api/v1/rooms").json()) == 1
