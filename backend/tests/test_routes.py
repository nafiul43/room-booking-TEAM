from fastapi.routing import APIRoute

from roombooker.api import app

DOC_PATHS = {"/openapi.json", "/docs", "/docs/oauth2-redirect", "/redoc"}


def test_every_route_starts_with_api():
    paths = [route.path for route in app.routes if route.path not in DOC_PATHS]
    assert "/api/health" in paths
    assert all(path.startswith("/api") for path in paths), paths
    assert any(isinstance(route, APIRoute) for route in app.routes)
