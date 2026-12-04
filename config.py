import os
from dotenv import load_dotenv

load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
NEWS_API_KEY = os.getenv("NEWS_API_KEY")
EMAIL_USER = os.getenv("EMAIL_USER")
EMAIL_PASS = os.getenv("EMAIL_PASS")
DISCORD_WEBHOOK_URL = os.getenv("DISCORD_WEBHOOK_URL")
WEBSITE_API_URL = os.getenv("WEBSITE_API_URL")
WEBSITE_API_KEY = os.getenv("WEBSITE_API_KEY")

COMPETITORS = ["OpenAI", "Anthropic", "Google DeepMind", "Meta AI", "Mistral AI", "xAI"]