import requests
from utils.logger import get_logger


class APIClient:
    """Reusable HTTP client shared by the API test suite."""

    def __init__(self, base_url, timeout=30, headers=None):
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout
        self.session = requests.Session()
        self.logger = get_logger("APIClient")
        if headers:
            self.session.headers.update(headers)

    def request(self, method, endpoint, **kwargs):
        url = f"{self.base_url}/{endpoint.lstrip('/')}"
        request_timeout = kwargs.pop("timeout", self.timeout)
        self.logger.info("Sending %s %s", method.upper(), url)
        try:
            response = self.session.request(
                method=method.upper(), url=url, timeout=request_timeout, **kwargs
            )
            self.logger.info("Received HTTP %s from %s", response.status_code, url)
            return response
        except requests.RequestException:
            self.logger.exception("Request failed: %s %s", method.upper(), url)
            raise

    def get(self, endpoint, **kwargs):
        return self.request("GET", endpoint, **kwargs)

    def post(self, endpoint, **kwargs):
        return self.request("POST", endpoint, **kwargs)

    def put(self, endpoint, **kwargs):
        return self.request("PUT", endpoint, **kwargs)

    def patch(self, endpoint, **kwargs):
        return self.request("PATCH", endpoint, **kwargs)

    def delete(self, endpoint, **kwargs):
        return self.request("DELETE", endpoint, **kwargs)

    def close(self):
        self.session.close()
        self.logger.info("HTTP session closed")
