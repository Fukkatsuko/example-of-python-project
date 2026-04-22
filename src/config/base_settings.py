import os
from pydantic_settings import BaseSettings, SettingsConfigDict

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../"))
ENV_FILE_PATH = os.path.join(BASE_DIR, ".env")


class Settings(BaseSettings):

    first_api_url: str
    first_api_key: str
    second_api_url: str
    second_ui_url: str

    user_email: str = "default@mail.com"
    user_password: str = "default_pass"

    model_config = SettingsConfigDict(
        env_file=ENV_FILE_PATH,
        env_file_encoding="utf-8"
    )


settings = Settings()
