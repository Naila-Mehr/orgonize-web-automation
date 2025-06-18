Feature: User should be able to signup/login

  Scenario: Successful login/signup flow
    Given user land on signup/login page
    Then user click on region
    Then user select the region
    Then user Enter number
    Then user select stay logged In
    Then user click on login/signup button
    Then user enter otp
    Then user is on account screen
    Then user select account
    Then user click on login
    Then user is on Dashboard