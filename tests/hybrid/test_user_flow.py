import allure
import re
import pytest
from faker.generator import random
from playwright.sync_api import expect


@allure.feature("Hybrid: Users")
@allure.story("Profile Settings")
class TestUserFlow:

    @allure.title("Change user info")
    @pytest.mark.parametrize("username, email, password, bio, image", [
        ("NewUser", f"new_{random.randint(1, 99)}@mail.com", "new_pass12345", "New bio", "https://dicebear.com")])
    def test_user_info_changes(self, auth_user, main_page, settings_page, conduit_api, login_page,
                               username, email, password, bio, image):
        main_page.visit("/")

        with allure.step("Go to the Settings Page"):
            main_page.click_settings_button()
            expect(settings_page.page).to_have_url(re.compile(r".*/settings"))

        with allure.step("Change user info"):
            settings_page.change_user_info(username, email, password, bio, image)

        with allure.step("UI: verify changing"):
            expect(settings_page.page).not_to_have_url(re.compile(r".*/settings"))
            expect(settings_page.page).to_have_url(re.compile(r".*source_example*"))

            expect(settings_page.page.locator(f"a[href*='/profile/{username}']")).to_be_visible()
            expect(main_page.page.locator("h4")).to_have_text(username)
            expect(main_page.page.locator("img.user-img")).to_have_attribute("src", image)

        with allure.step("API: verify changing"):
            response = conduit_api.get_current_user()

            assert response.json()["user"]["image"] == image
            assert response.json()["user"]["username"] == username
            assert response.json()["user"]["email"] == email
            assert response.json()["user"]["bio"] == bio

    @allure.title("Logout via UI")
    def test_logout(self, auth_user, conduit_api, settings_page, main_page):
        with allure.step("Logout from Setting page"):
            settings_page.visit(f"/settings")
            settings_page.logout()

        with allure.step("Verify of logout"):
            expect(main_page.page).not_to_have_url(re.compile(r".*/settings"))
            expect(main_page.page).to_have_url(re.compile(r".*source_example*"))

            expect(main_page.login_link).to_be_visible()
            expect(main_page.register_link).to_be_visible()
            expect(main_page.new_post_link).not_to_be_visible()
