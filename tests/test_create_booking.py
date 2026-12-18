def test_create_booking(api_client, booking_payload):
    response = api_client.post("/booking", json=booking_payload)
    assert response.status_code == 200
    body = response.json()
    assert isinstance(body.get("bookingid"), int)
    assert body["booking"]["firstname"] == booking_payload["firstname"]
    assert body["booking"]["lastname"] == booking_payload["lastname"]
