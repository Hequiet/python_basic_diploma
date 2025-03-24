import os

from dotenv import load_dotenv
from pydantic import SecretStr, StrictStr
from pydantic_settings import BaseSettings

load_dotenv()


class TgSettings(BaseSettings):
    bot_token: SecretStr = os.getenv('BOT_TOKEN', None)


class SiteSettings(BaseSettings):
    api_key: SecretStr = os.getenv('API_KEY', None)
    url_site: StrictStr = os.getenv('URL_SITE', None)
