def test_update_booking(api_client, booking_payload, auth_headers):
    created = api_client.post("/booking", json=booking_payload)
    assert created.status_code == 200
    booking_id = created.json()["bookingid"]

    updated_payload = dict(booking_payload)
    updated_payload["firstname"] = "UpdatedName"
    response = api_client.put(
        f"/booking/{booking_id}", json=updated_payload, headers=auth_headers
    )
    assert response.status_code == 200
    assert response.json()["firstname"] == "UpdatedName"


def test_partial_update_booking(api_client, booking_payload, auth_headers):
    created = api_client.post("/booking", json=booking_payload)
    assert created.status_code == 200
    booking_id = created.json()["bookingid"]

    response = api_client.patch(
        f"/booking/{booking_id}",
        json={"firstname": "PartiallyUpdated"},
        headers=auth_headers,
    )
    assert response.status_code == 200
    assert response.json()["firstname"] == "PartiallyUpdated"
