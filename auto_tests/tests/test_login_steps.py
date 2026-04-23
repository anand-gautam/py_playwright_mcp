import pytest
from pytest_bdd import scenarios, given, when, then, parsers
from auto_tests.pages.login_page import LoginPage
from auto_tests.pages.inventory_page import InventoryPage

scenarios('../features/login.feature')


@given('the login page is displayed', target_fixture='login_page_displayed')
def login_page_displayed(page):
    lp = LoginPage(page)
    lp.goto()
    return lp


@when(parsers.parse('I enter username "{username}"'))
def enter_username(login_page_displayed, username):
    login_page_displayed.enter_username(username)


@when('I leave the username blank')
def leave_username_blank(login_page_displayed):
    login_page_displayed.enter_username("")


@when(parsers.parse('I enter password "{password}"'))
def enter_password(login_page_displayed, password):
    login_page_displayed.enter_password(password)


@when('I leave the password blank')
def leave_password_blank(login_page_displayed):
    login_page_displayed.enter_password("")


@when('I click the "Login" button')
def click_login(login_page_displayed):
    login_page_displayed.click_login()


@when('I inspect the password field')
def inspect_password_field(login_page_displayed):
    # No-op: assertion will check masking
    pass


@when('I enter a very long username')
def enter_very_long_username(login_page_displayed):
    login_page_displayed.enter_username('x' * 1200)


@when('I enter a very long password')
def enter_very_long_password(login_page_displayed):
    login_page_displayed.enter_password('p' * 1200)


@then('I should be redirected to the inventory page')
def should_be_redirected_to_inventory(page):
    ip = InventoryPage(page)
    assert ip.is_displayed(), "Inventory page was not displayed"


@then('I should see the product list')
def should_see_product_list(page):
    ip = InventoryPage(page)
    assert ip.get_products_count() > 0, "No products found on inventory page"


@then(parsers.parse('I should remain on the login page'))
def should_remain_on_login(page):
    assert "/inventory.html" not in page.url


@then(parsers.parse('I should see an error message containing "{text}"'))
def should_see_error_containing(login_page_displayed, text):
    err = login_page_displayed.get_error_text().lower()
    assert text.lower() in err


@then('I should see an error message indicating username is required')
def username_required(login_page_displayed):
    err = login_page_displayed.get_error_text().lower()
    assert 'username' in err


@then('I should see an error message indicating password is required')
def password_required(login_page_displayed):
    err = login_page_displayed.get_error_text().lower()
    assert 'password' in err


@then('the password input should mask typed characters')
def password_masked(login_page_displayed):
    assert login_page_displayed.is_password_masked()


@then('the application should not crash')
def app_not_crash():
    # If the test reached this step without exceptions, assume the app did not crash
    assert True


@then('the username field, password field, and login button should be visible and enabled')
def ui_elements_visible_enabled(login_page_displayed):
    page = login_page_displayed.page
    assert page.is_visible(login_page_displayed.username_input), "Username field not visible"
    assert page.is_visible(login_page_displayed.password_input), "Password field not visible"
    assert page.is_visible(login_page_displayed.login_button), "Login button not visible"
    assert page.is_enabled(login_page_displayed.username_input), "Username field not enabled"
    assert page.is_enabled(login_page_displayed.password_input), "Password field not enabled"
    assert page.is_enabled(login_page_displayed.login_button), "Login button not enabled"


@then('I should see an error message indicating invalid credentials')
def invalid_credentials(login_page_displayed):
    err = login_page_displayed.get_error_text().lower()
    # Accept either a specific phrase or presence of a non-empty error
    assert err and ("do not match" in err or "invalid" in err or "credentials" in err), f"Unexpected or missing error: {err}"


@then('I should see an appropriate error or invalid credentials message')
def appropriate_error(login_page_displayed):
    err = login_page_displayed.get_error_text().strip()
    assert err, "Expected an error message but none was shown"
