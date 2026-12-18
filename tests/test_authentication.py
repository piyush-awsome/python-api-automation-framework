def test_authentication_token_is_created(auth_token):
    assert isinstance(auth_token, str)
    assert len(auth_token) > 0
