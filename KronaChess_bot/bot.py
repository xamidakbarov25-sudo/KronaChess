import os
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    CallbackQueryHandler,
    ContextTypes,
)

TOKEN = os.getenv("BOT_TOKEN", "9041679762:AAEV2Damq067Z1BWpnFXrU7J4__FAJajBhY")
ZIP_FILE_PATH = "KronaChess.zip"
GITHUB_URL = "https://github.com/xamidakbarov25-sudo/KronaChess"
TG_URL = "https://t.me/Spo653"
IG_URL = "https://www.instagram.com/xamid.on/"


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("📥 Faylni olish (ZIP)", callback_data="get_zip")],
        [InlineKeyboardButton("🌐 GitHub sahifasi", url=GITHUB_URL)],
        [
            InlineKeyboardButton("📢 Telegram", url=TG_URL),
            InlineKeyboardButton("📸 Instagram", url=IG_URL),
        ],
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    text = (
        "Assalomu alaykum! **KronaChess** yordamchi botiga xush kelibsiz.\n\n"
        "Kengaytmani yuklab olish uchun quyidagi **📥 Faylni olish (ZIP)** tugmasini bosing:"
    )
    await update.message.reply_text(
        text, reply_markup=reply_markup, parse_mode="Markdown"
    )


async def send_zip_callback(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    if query.data == "get_zip":
        if os.path.exists(ZIP_FILE_PATH):
            with open(ZIP_FILE_PATH, "rb") as f:
                await query.message.reply_document(
                    document=f,
                    filename="KronaChess.zip",
                    caption=(
                        "✅ **KronaChess** tayyor!\n\n"
                        "**O‘rnatish tartibi:**\n"
                        "1. ZIP arxivni papkaga chiqaring (`Extract all`).\n"
                        "2. Chrome brauzerida `chrome://extensions` sahifasini oching.\n"
                        "3. Yuqori o‘ngda **Developer mode** ni yoqing.\n"
                        "4. **Load unpacked** ni bosib chiqarilgan `KronaChess_Release` papkasini tanlang."
                    ),
                    parse_mode="Markdown",