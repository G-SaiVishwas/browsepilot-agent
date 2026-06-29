import os
import sys

from dotenv import load_dotenv

from browser_use import BrowserProfile, ChatOpenAI

load_dotenv()

SYSTEM_MESSAGE = (
	'You are BrowsePilot Agent, an AI browser automation assistant. '
	'Complete the assigned task efficiently and return a concise, accurate summary.'
)

DEFAULT_MODEL = 'gpt-4.1-mini'


def validate_api_key() -> str:
	api_key = os.getenv('OPENAI_API_KEY', '').strip()
	if not api_key or api_key.startswith('sk-your-'):
		print('Error: OPENAI_API_KEY is not set. Copy .env.example to .env and add your key.')
		sys.exit(1)
	return api_key


def get_llm() -> ChatOpenAI:
	validate_api_key()
	return ChatOpenAI(model=DEFAULT_MODEL)


def get_browser_profile(*, headless: bool | None = None) -> BrowserProfile:
	if headless is None:
		headless = os.getenv('HEADLESS', 'true').lower() != 'false'
	return BrowserProfile(headless=headless)
