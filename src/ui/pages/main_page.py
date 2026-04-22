from playwright.sync_api import Page, expect
from src.ui.pages.base_page import BasePage
import allure
import re


class MainPage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)
        self.login_link = self.page.get_by_role("link", name="Sign in")
        self.register_link = self.page.get_by_role("link", name="Sign up")
        self.first_article_link = self.page.locator(".article-preview").first.locator(".preview-link")

        # Buttons that the guest should NOT see
        self.new_post_link = self.page.get_by_role("link", name="New Article")
        self.setting_link = self.page.get_by_role("link", name="Settings")

        # Empty feed message
        self.empty_feed_message = self.page.get_by_text("No articles are here... yet.")

        # Tags
        self.tags = self.page.locator(".tag-list a")
        self.active_tag_tab = self.page.locator(".feed-toggle .nav-link.active")

    @allure.step("Click the 'New Article' button in the header")
    def click_new_article_button(self):
        self.new_post_link.click()

    @allure.step("Click the 'Settings' button in the header")
    def click_settings_button(self):
        self.setting_link.click()

    def click_the_first_article_in_global_feed(self):
        expect(self.first_article_link).to_be_visible()
        article_title = self.first_article_link.inner_text()

        with allure.step(f"Click on the first article: '{article_title}'"):
            self.first_article_link.click()

        with allure.step(f"Checking that the article has opened"):
            expect(self.page).to_have_url(re.compile(r".*/article/.*"))
