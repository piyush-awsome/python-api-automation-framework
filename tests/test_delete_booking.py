def test_delete_booking(api_client, booking_payload, auth_headers):
    created = api_client.post("/booking", json=booking_payload)
    assert created.status_code == 200
    booking_id = created.json()["bookingid"]

    deleted = api_client.delete(f"/booking/{booking_id}", headers=auth_headers)
    assert deleted.status_code in (201, 200)

    follow_up = api_client.get(f"/booking/{booking_id}")
    assert follow_up.status_code == 404
