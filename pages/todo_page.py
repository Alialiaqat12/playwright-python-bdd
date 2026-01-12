from playwright.sync_api import Page, expect

class TodoPage:
    def __init__(self, page: Page):
        self.page = page
        self.todo_input = page.locator(".new-todo")
        self.todo_list = page.locator(".todo-list li")
        self.todo_toggle = lambda text: page.locator(f'//label[text()="{text}"]/../input[@class="toggle"]')

    def go_to_page(self):
        self.page.goto("https://demo.playwright.dev/todomvc/#/")

    def is_loaded(self):
        expect(self.todo_input).to_be_visible()

    def add_todo(self, text):
        self.todo_input.fill(text)
        self.page.keyboard.press("Enter")

    def get_todo_text(self, index=0):
        return self.todo_list.nth(index).text_content()

    def complete_todo(self, text):
        self.todo_toggle(text).check()

    def is_completed(self, text):
    # Select the li element containing the label with the text
        li = self.page.locator(f'//li[.//label[text()="{text}"]]')
        return "completed" in li.get_attribute("class")

