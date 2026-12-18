def test_get_all_bookings(api_client):
    response = api_client.get("/booking")
    assert response.status_code == 200
    assert isinstance(response.json(), list)
    assert "application/json" in response.headers.get("Content-Type", "")


def test_get_booking_with_invalid_id(api_client):
    response = api_client.get("/booking/999999999")
    assert response.status_code == 404
