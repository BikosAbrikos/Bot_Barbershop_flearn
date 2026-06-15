import os
from dotenv import load_dotenv

load_dotenv()

BOT_TOKEN: str = os.getenv("BOT_TOKEN", "")
OPENAI_API_KEY: str = os.getenv("OPENAI_API_KEY", "")
ADMIN_ID: int = int(os.getenv("ADMIN_ID", "0"))
DATABASE_PATH: str = "barberkz.db"
