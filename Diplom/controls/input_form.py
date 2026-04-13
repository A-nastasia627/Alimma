from playwright.sync_api import Page, Locator
from controls.base_control import BaseControl


class InputForm(BaseControl):
    ''' Инпуты в форме запись на прием '''
    def __init__(self, page: Page,
                 wrapper: Locator):
        super().__init__(page, wrapper)

    def get_input_name(self):
        return self.wrapper.locator('input[name="your-name"]')

    def fill_input_name(self, name: str):
        self.get_input_name().fill(name)

    def get_input_telephone(self):
        return self.wrapper.locator('input[name="tel-214"]')

    def fill_input_telephone(self, number):
        self.get_input_telephone().fill(number)

    def get_input_date(self):
        return self.wrapper.locator('input[name="date-464"]')

    def fill_input_date(self, date):
        self.get_input_date().fill(date)

    def get_input_comment(self):
        return self.wrapper.locator('textarea[name="textarea-835"]')

    def fill_input_comment(self, text: str):
        self.get_input_comment().fill(text)

    def get_error_input(self, name: str):
        wrap = self.wrapper.locator(f'span.wpcf7-form-control-wrap[data-name="{name}"]')
        return wrap.locator('.wpcf7-not-valid-tip')
