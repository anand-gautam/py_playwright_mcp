import os
import pytest
from playwright.sync_api import sync_playwright, Page


@pytest.fixture(scope="session")
def _playwright():
    # Start Playwright once per test session (per xdist worker process)
    pw = sync_playwright().start()
    yield pw
    pw.stop()


@pytest.fixture(scope="session")
def browser(_playwright):
    # Launch a single browser instance per session/worker to be used by tests in that process
    browser = _playwright.chromium.launch(headless=False, args=["--start-maximized"], slow_mo=50)
    yield browser
    browser.close()


@pytest.fixture(scope="function")
def page(browser, request) -> Page:
    # Create a fresh browser context and page for each test to isolate state
    context = browser.new_context(viewport={"width": 1280, "height": 800})
    page = context.new_page()

    # Ensure the allure-results/screenshots dir exists for failure artifacts
    screenshots_dir = os.path.join(os.getcwd(), "allure-results", "screenshots")
    os.makedirs(screenshots_dir, exist_ok=True)

    yield page

    # Teardown: capture a screenshot if the test failed
    rep_call = getattr(request.node, "rep_call", None)
    if rep_call and rep_call.failed:
        # safe filename from nodeid
        safe_nodeid = request.node.nodeid.replace("::", "__").replace("/", "_").replace("\\", "_")
        screenshot_path = os.path.join(screenshots_dir, f"{safe_nodeid}.png")
        try:
            page.screenshot(path=screenshot_path, full_page=True)
            # attach to allure if available
            try:
                import allure
                with open(screenshot_path, "rb") as fh:
                    allure.attach(fh.read(), name=safe_nodeid, attachment_type=allure.attachment_type.PNG)
            except Exception:
                # if allure isn't available, ignore attachment step
                pass
        except Exception:
            pass

    context.close()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    # called for each phase of a test call (setup, call, teardown)
    # attach the result to the item so fixtures can access it in teardown
    outcome = yield
    rep = outcome.get_result()
    setattr(item, "rep_" + rep.when, rep)
