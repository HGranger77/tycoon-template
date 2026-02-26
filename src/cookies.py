import json
from flask import request


def load_resources_from_cookies(basic_resources):
    """Load resources from cookies if they exist, otherwise use defaults."""
    resources_cookie = request.cookies.get('game_resources')
    if resources_cookie:
        try:
            loaded = json.loads(resources_cookie)
            basic_resources.update(loaded)
        except (json.JSONDecodeError, Exception):
            # If cookie is corrupted, use defaults
            basic_resources.update({"wood": 0, "stone": 0, "gold": 0})


def save_resources_to_cookie(response, basic_resources):
    """Save current resources to a cookie in the response."""
    cookie_value = json.dumps(basic_resources)
    response.set_cookie(
        'game_resources',
        cookie_value,
        max_age=31536000,  # 1 year in seconds
        httponly=True,
        samesite='Lax'
    )
    return response
