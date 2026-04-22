import allure
import re
from playwright.sync_api import expect


class TestContentVisibility:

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
