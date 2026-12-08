from pathlib import Path

import pytest
import pytest_html

from pom.cart_page import CartPage
from pom.checkout_page import CheckoutPage
from pom.login_page import LoginPage
from pom.search_page import SearchPage
from utils.api_client import ReqResClient


@pytest.fixture(scope="function")
def ui_flow(page):
    """Instantiate the UI page object classes needed by a test scenario."""
    return {
        "login": LoginPage(page),
        "search": SearchPage(page),
        "cart": CartPage(page),
        "checkout": CheckoutPage(page),
    }


@pytest.fixture(scope="function")
def api_client(playwright):
    """Return a scoped ReqRes API client for a test."""
    request_context = playwright.request.new_context()
    yield ReqResClient(request_context)
    request_context.dispose()


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Capture a screenshot automatically when a test fails and attach it to HTML output."""
    outcome = yield
    report = outcome.get_result()
    extra = getattr(report, "extra", [])

    if report.when == "call" and report.failed:
        if "page" in item.fixturenames:
            page = item.funcargs["page"]
            screenshot_dir = Path("reports/screenshots")
            screenshot_dir.mkdir(parents=True, exist_ok=True)
            screenshot_path = screenshot_dir / f"{item.name}.png"
            page.screenshot(path=screenshot_path)
            html = (
                f'<div><img src="screenshots/{item.name}.png" alt="screenshot" style="width:304px;height:228px;" '
                f'onclick="window.open(this.src)" align="right"/></div>'
            )
            extra.append(pytest_html.extras.html(html))
        report.extra = extra
