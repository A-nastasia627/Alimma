from playwright.sync_api import Page, Locator, expect
from components.base_component import BaseComponent
from controls.button_form import ButtonForm
from controls.input_form import InputForm


class FormRecording(BaseComponent):
    ''' Форма записи на прием'''

    def __init__(self, page: Page):
        wrapper = page.locator("#popmake-3802")
        super().__init__(page, wrapper)
        self.title_form = self.wrapper.locator(".pum-title")
        self.success_message = self.wrapper.locator(".form_success")

    def check_title(self, title):
        expect(self.title_form).to_have_text(title)

    def get_button_recording(self):
        return ButtonForm(self.page, self.wrapper)

    def click_button_recording(self):
        self.get_button_recording().click_button_recording()

    def get_input_form(self):
        return InputForm(self.page, self.wrapper)

    def fill_input_name(self, name: str):
        self.get_input_form().fill_input_name(name)

    def fill_input_telephone(self, number):
        self.get_input_form().fill_input_telephone(number)

    def fill_input_date(self, date):
        self.get_input_form().fill_input_date(date)

    def fill_input_comment(self, text: str):
        self.get_input_form().fill_input_comment(text)

    def get_success_message(self):
        expect(self.success_message.locator("p span")).to_have_text("Ваша заявка успешно отправлена!")
        expect(self.success_message.locator("p").last).to_have_text("Наш менеджер скоро с вами свяжется")

    def get_name_error(self) -> Locator:
        return self.get_input_form().get_error_input("your-name")

    def get_telephone_error(self) -> Locator:
        return self.get_input_form().get_error_input("tel-214")

    def get_date_error(self) -> Locator:
        return self.get_input_form().get_error_input("date-464")

    def get_name_label(self) -> Locator:
        return self.wrapper.locator('label.form_name')

    def get_phone_label(self) -> Locator:
        return self.wrapper.locator('label.form_phone')

    def get_date_label(self) -> Locator:
        return self.wrapper.locator('label.form_date')
