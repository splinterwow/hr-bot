# from dotenv import load_dotenv
# import os

# load_dotenv()

# BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
# ADMIN_CHAT_ID = os.getenv("ADMIN_CHAT_ID")
# MEDIA_CHANNEL_ID = os.getenv("MEDIA_CHANNEL_ID")
# WELCOME_VIDEO_ID = os.getenv("WELCOME_VIDEO_ID")
# ADMIN_PASSWORD = os.getenv("ADMIN_PASSWORD")
# VIDEO_EXAMPLE_ID = "DQACAgIAAxkBAAIC3Gj8s7uE79D_dJvXvol0KAhYe-m1AALYeQACDJPRS9RDon-sxYTgNgQ"

# PROXY_URL = os.getenv("PROXY_URL")
# PROXY_USERNAME = os.getenv("PROXY_USERNAME")
# PROXY_PASSWORD = os.getenv("PROXY_PASSWORD")

# POSITIONS = {
#     "sales": "Sotuv menejeri",
#     "smm": "SMM mutaxassisi",
#     "copywriter": "Kopirayter",
#     "volunteer": "Valantyor"
# }

from dotenv import load_dotenv
import os

load_dotenv()

BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
ADMIN_CHAT_ID = os.getenv("ADMIN_CHAT_ID")
MEDIA_CHANNEL_ID = os.getenv("MEDIA_CHANNEL_ID")
WELCOME_VIDEO_ID = os.getenv("WELCOME_VIDEO_ID")
ADMIN_PASSWORD = os.getenv("ADMIN_PASSWORD")

PROXY_URL = os.getenv("PROXY_URL")
PROXY_USERNAME = os.getenv("PROXY_USERNAME")
PROXY_PASSWORD = os.getenv("PROXY_PASSWORD")

# Admin tomonidan boshqariladigan vakansiyalar
POSITIONS = {
    "kassir": "Kassir",
    "sales": "Sotuv menejeri",
    "seller": "Sotuvchi",
    "smm": "SMM mutaxassisi",
    "supply": "Ta'minotchi"
}