Feature: Sauce Demo Login
  As a user of the Sauce Demo site
  I want to authenticate using the login page
  So that I can access the inventory when authorized

  Background:
    Given the login page is displayed

  Scenario: Successful login with standard_user
    When I enter username "standard_user"
    And I enter password "secret_sauce"
    And I click the "Login" button
    Then I should be redirected to the inventory page
    And I should see the product list

  Scenario: Locked out user cannot login
    When I enter username "locked_out_user"
    And I enter password "secret_sauce"
    And I click the "Login" button
    Then I should remain on the login page
    And I should see an error message containing "locked out"

  Scenario Outline: Invalid credentials
    When I enter username "<username>"
    And I enter password "<password>"
    And I click the "Login" button
    Then I should remain on the login page
    And I should see an error message containing "do not match any user"

    Examples:
      | username     | password      |
      | invalid_user | wrong_pass    |
      | standard_user| wrong_pass    |
      | invalid_user | secret_sauce  |

  Scenario: Empty username and password
    When I leave the username blank
    And I leave the password blank
    And I click the "Login" button
    Then I should see an error message indicating username is required

  Scenario: Empty username
    When I leave the username blank
    And I enter password "secret_sauce"
    And I click the "Login" button
    Then I should see an error message indicating username is required

  Scenario: Empty password
    When I enter username "standard_user"
    And I leave the password blank
    And I click the "Login" button
    Then I should see an error message indicating password is required

  Scenario: Password is masked
    When I inspect the password field
    Then the password input should mask typed characters

  Scenario: SQL injection attempt is rejected
    When I enter username "'; DROP TABLE users;--"
    And I enter password "secret_sauce"
    And I click the "Login" button
    Then I should remain on the login page
    And I should see an error message indicating invalid credentials

  Scenario: Very long input values are handled gracefully
    When I enter a very long username
    And I enter a very long password
    And I click the "Login" button
    Then the application should not crash
    And I should see an appropriate error or invalid credentials message

  Scenario: UI elements are present
    Then the username field, password field, and login button should be visible and enabled

