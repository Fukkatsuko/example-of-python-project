import allure
import pytest
import re
from playwright.sync_api import expect


@allure.feature("UI: Articles")
@allure.story("Create and comment article")
class TestArticleEditor:

    @allure.title("Create article with empty fields")
    @pytest.mark.parametrize("title, description, body, errors", [
        ("Article", "description", "", ["body can't be blank"]),
        ("", "description", "Text of the Article", ["title can't be blank"]),
        ("Article", "", "Text of the Article", ["description can't be blank"]),
        ("", "", "", [
            "title can't be blank",
            "description can't be blank",
            "body can't be blank"
        ])
    ])
    def test_article_empty_fields_validation(self, editor_page, title, description, body, errors):
        with allure.step(f"Create an article with data: {title}, {description}, {body}"):
            editor_page.create_article(title, description, body)

        with allure.step("Checking for all expected error messages"):
            for error in errors:
                editor_page.check_validation_error(error)

    @allure.title("Disabling comments for unauthorized users")
    def test_guest_cannot_comment(self, main_page, article_page):
        with allure.step("Opening the main page as a guest"):
            main_page.visit("/")

        with allure.step("Jump to the first article from the 'Global Feed' list"):
            main_page.click_the_first_article_in_global_feed()

        with allure.step("Checking that the comment block is not displayed"):
            expect(article_page.comment_field).not_to_be_visible()

        with allure.step("Checking the authorization call"):
            expect(article_page.page.get_by_text(re.compile(r"Sign in or sign up", re.I))).to_be_visible()

