
import requests

BASE_URL = "https://restful-booker.herokuapp.com"


def test_create_booking():
    # Booking details to send to the API
    booking_data = {
        "firstname": "Dharini",
        "lastname": "Automation",
        "totalprice": 150,
        "depositpaid": True,
        "bookingdates": {
            "checkin": "2026-12-20",
            "checkout": "2026-12-25"
        },
        "additionalneeds": "Breakfast"
    }

    # Send POST request to create a booking
    response = requests.post(
        f"{BASE_URL}/booking",
        json=booking_data,
        timeout=30
    )

    # Verify the API response
    assert response.status_code == 200

    response_data = response.json()

    # Verify that a booking ID was generated
    assert "bookingid" in response_data

    # Verify that the returned booking details match
    assert response_data["booking"]["firstname"] == "Dharini"
    assert response_data["booking"]["lastname"] == "Automation"
    assert response_data["booking"]["totalprice"] == 150

    print("Booking created successfully!")
    print("Booking ID:", response_data["bookingid"])


def test_retrieve_booking():
    # Create a booking first
    booking_data = {
        "firstname": "Dharini",
        "lastname": "Automation",
        "totalprice": 150,
        "depositpaid": True,
        "bookingdates": {
            "checkin": "2026-12-20",
            "checkout": "2026-12-25"
        },
        "additionalneeds": "Breakfast"
    }

    create_response = requests.post(
        f"{BASE_URL}/booking",
        json=booking_data,
        timeout=30
    )

    assert create_response.status_code == 200

    booking_id = create_response.json()["bookingid"]

    # Retrieve the newly created booking
    get_response = requests.get(
        f"{BASE_URL}/booking/{booking_id}",
        timeout=30
    )

    assert get_response.status_code == 200

    retrieved_booking = get_response.json()

    assert retrieved_booking["firstname"] == "Dharini"
    assert retrieved_booking["lastname"] == "Automation"

    print("Booking retrieved successfully!")
    print("Booking ID:", booking_id)


def test_update_booking():
    # Create a booking
    booking_data = {
        "firstname": "Dharini",
        "lastname": "Automation",
        "totalprice": 150,
        "depositpaid": True,
        "bookingdates": {
            "checkin": "2026-12-20",
            "checkout": "2026-12-25"
        },
        "additionalneeds": "Breakfast"
    }

    create_response = requests.post(
        f"{BASE_URL}/booking",
        json=booking_data,
        timeout=30
    )

    assert create_response.status_code == 200
    booking_id = create_response.json()["bookingid"]

    # Generate authentication token
    auth_response = requests.post(
        f"{BASE_URL}/auth",
        json={
            "username": "admin",
            "password": "password123"
        },
        timeout=30
    )

    assert auth_response.status_code == 200
    token = auth_response.json()["token"]

    # Updated booking details
    updated_data = {
        "firstname": "Dharini",
        "lastname": "Updated",
        "totalprice": 250,
        "depositpaid": False,
        "bookingdates": {
            "checkin": "2026-12-22",
            "checkout": "2026-12-28"
        },
        "additionalneeds": "Lunch"
    }

    update_response = requests.put(
        f"{BASE_URL}/booking/{booking_id}",
        json=updated_data,
        headers={
            "Cookie": f"token={token}",
            "Content-Type": "application/json"
        },
        timeout=30
    )

    assert update_response.status_code == 200

    updated_booking = update_response.json()

    assert updated_booking["lastname"] == "Updated"
    assert updated_booking["totalprice"] == 250
    assert updated_booking["depositpaid"] is False
    assert updated_booking["additionalneeds"] == "Lunch"

    print("Booking updated successfully!")
    print("Booking ID:", booking_id)


def test_partial_update_booking():
    # Create a booking
    booking_data = {
        "firstname": "Dharini",
        "lastname": "Automation",
        "totalprice": 150,
        "depositpaid": True,
        "bookingdates": {
            "checkin": "2026-12-20",
            "checkout": "2026-12-25"
        },
        "additionalneeds": "Breakfast"
    }

    create_response = requests.post(
        f"{BASE_URL}/booking",
        json=booking_data,
        timeout=30
    )

    assert create_response.status_code == 200
    booking_id = create_response.json()["bookingid"]

    # Generate authentication token
    auth_response = requests.post(
        f"{BASE_URL}/auth",
        json={
            "username": "admin",
            "password": "password123"
        },
        timeout=30
    )

    assert auth_response.status_code == 200
    token = auth_response.json()["token"]

    # Update only the additionalneeds field
    patch_response = requests.patch(
        f"{BASE_URL}/booking/{booking_id}",
        json={"additionalneeds": "Dinner"},
        headers={
            "Cookie": f"token={token}",
            "Content-Type": "application/json"
        },
        timeout=30
    )

    assert patch_response.status_code == 200

    updated_booking = patch_response.json()

    # Verify the requested field changed
    assert updated_booking["additionalneeds"] == "Dinner"

    # Verify other fields remained unchanged
    assert updated_booking["firstname"] == "Dharini"
    assert updated_booking["lastname"] == "Automation"
    assert updated_booking["totalprice"] == 150
    assert updated_booking["depositpaid"] is True

    print("Partial booking update successful!")
    print("Booking ID:", booking_id)


def test_delete_booking():
    # Create a booking
    booking_data = {
        "firstname": "Dharini",
        "lastname": "Automation",
        "totalprice": 150,
        "depositpaid": True,
        "bookingdates": {
            "checkin": "2026-12-20",
            "checkout": "2026-12-25"
        },
        "additionalneeds": "Breakfast"
    }

    create_response = requests.post(
        f"{BASE_URL}/booking",
        json=booking_data,
        timeout=30
    )

    assert create_response.status_code == 200
    booking_id = create_response.json()["bookingid"]

    # Generate authentication token
    auth_response = requests.post(
        f"{BASE_URL}/auth",
        json={
            "username": "admin",
            "password": "password123"
        },
        timeout=30
    )

    assert auth_response.status_code == 200
    token = auth_response.json()["token"]

    # Delete the booking
    delete_response = requests.delete(
        f"{BASE_URL}/booking/{booking_id}",
        headers={"Cookie": f"token={token}"},
        timeout=30
    )

    assert delete_response.status_code == 201

    # Verify the booking is no longer available
    get_response = requests.get(
        f"{BASE_URL}/booking/{booking_id}",
        timeout=30
    )

    assert get_response.status_code == 404

    print("Booking deleted successfully!")
    print("Booking ID:", booking_id)


def test_update_booking_without_authentication():
    # Create a booking
    booking_data = {
        "firstname": "Dharini",
        "lastname": "Automation",
        "totalprice": 150,
        "depositpaid": True,
        "bookingdates": {
            "checkin": "2026-12-20",
            "checkout": "2026-12-25"
        },
        "additionalneeds": "Breakfast"
    }

    create_response = requests.post(
        f"{BASE_URL}/booking",
        json=booking_data,
        timeout=30
    )

    assert create_response.status_code == 200
    booking_id = create_response.json()["bookingid"]

    # Attempt a full update without an authentication token
    updated_data = {
        "firstname": "Dharini",
        "lastname": "UnauthorizedUpdate",
        "totalprice": 250,
        "depositpaid": False,
        "bookingdates": {
            "checkin": "2026-12-22",
            "checkout": "2026-12-28"
        },
        "additionalneeds": "Lunch"
    }

    update_response = requests.put(
        f"{BASE_URL}/booking/{booking_id}",
        json=updated_data,
        headers={"Content-Type": "application/json"},
        timeout=30
    )

    # Verify that the API rejects the unauthenticated update
    assert update_response.status_code == 403

    # Verify the original booking remains unchanged
    get_response = requests.get(
        f"{BASE_URL}/booking/{booking_id}",
        timeout=30
    )

    assert get_response.status_code == 200

    existing_booking = get_response.json()

    assert existing_booking["lastname"] == "Automation"
    assert existing_booking["totalprice"] == 150

    print("Unauthenticated update correctly rejected!")
    print("Booking ID:", booking_id)
