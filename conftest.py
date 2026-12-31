import pytest


@pytest.fixture(autouse=True)
def save_screenshot(page, request):
    yield
    # Runs after every test, also when it fails
    page.screenshot(path=f"screenshots/{request.function.__name__}.png")
