
import os

from dotenv import load_dotenv


# Load environment variables from project root .env
PROJECT_ROOT = os.path.dirname(os.path.abspath(__file__))

ENV_FILE = os.path.join(PROJECT_ROOT, ".env")

load_dotenv(ENV_FILE)


OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")


if not OPENAI_API_KEY:
    raise ValueError(
        "OPENAI_API_KEY is missing. "
        "Please configure it in the project root .env file."
    )
