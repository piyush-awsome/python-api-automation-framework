from utils.logger import get_logger

logger = get_logger("Authentication")


def create_token(api_client, username, password):
    """Request a Restful Booker token; return token string or raise an error."""
    response = api_client.post(
        "/auth", json={"username": username, "password": password}
    )
    if response.status_code != 200:
        raise RuntimeError(
            f"Token request failed: HTTP {response.status_code} - {response.text}"
        )
    token = response.json().get("token")
    if not token:
        raise RuntimeError("Authentication response did not contain a token")
    logger.info("Authentication token created")
    return token
