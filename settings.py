import os

from dotenv import load_dotenv
from pydantic import SecretStr, StrictStr
from pydantic_settings import BaseSettings

load_dotenv()


class TgSettings(BaseSettings):
    tg_api_key: SecretStr = os.getenv('TG_API_KEY', None)
