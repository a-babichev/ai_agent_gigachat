from dataclasses import dataclass
import os
from dotenv import load_dotenv

load_dotenv()


@dataclass
class Settings:
    bot_token: str
    gigachat_key: str


def get_settings() -> Settings:
    return Settings(
        bot_token=os.getenv('BOT_TOKEN'),
        gigachat_key=os.getenv('AUTH_KEY'),
    )


settings = get_settings()
