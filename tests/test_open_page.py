from pytest_bdd import scenarios, given, when, then
from playwright.sync_api import sync_playwright
from pages.todo_page import TodoPage

# Link feature file
scenarios('../features/todo.feature')

@given("I open the TodoMVC page")
def open_page():
    global playwright, browser, page, todo_page
    playwright = sync_playwright().start()
    browser = playwright.chromium.launch(headless=False)
    page = browser.new_page()
    todo_page = TodoPage(page)
    todo_page.go_to_page()

@then("I should see the new todo input")
def verify_input_visible():
    todo_page.is_loaded()
    browser.close()
    playwright.stop()

@when('I add a todo "Buy milk"')
def add_todo_buy_milk():
    todo_page.add_todo("Buy milk")

@then('I should see "Buy milk" in the todo list')
def verify_todo_buy_milk():
    assert todo_page.get_todo_text() == "Buy milk"
    browser.close()
    playwright.stop()

@when('I add a todo "Walk dog"')
def add_todo_walk_dog():
    todo_page.add_todo("Walk dog")

@when('I mark the todo "Walk dog" as completed')
def complete_todo_walk_dog():
    todo_page.complete_todo("Walk dog")

@then('"Walk dog" should be completed')
def verify_todo_completed():
    assert todo_page.is_completed("Walk dog")
    browser.close()
    playwright.stop()
