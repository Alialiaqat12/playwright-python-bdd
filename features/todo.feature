Feature: TodoMVC automation
  As a user
  I want to interact with the TodoMVC app
  So that I can manage todos

  Scenario: Verify the page is loaded
    Given I open the TodoMVC page
    Then I should see the new todo input

  Scenario: Add a single todo
    Given I open the TodoMVC page
    When I add a todo "Buy milk"
    Then I should see "Buy milk" in the todo list

  Scenario: Complete a todo
    Given I open the TodoMVC page
    When I add a todo "Walk dog"
    And I mark the todo "Walk dog" as completed
    Then "Walk dog" should be completed
