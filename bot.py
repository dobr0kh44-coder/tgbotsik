import asyncio
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, MessageHandler, filters, ContextTypes

# ✏️ Измените эти значения под себя
BOT_TOKEN = "8652356070:AAFSknas3mKkqs4L4R12ITcTRftartdtw4E"
YOUR_CHANNEL_USERNAME = "https://t.me/Dobr0deiChannel"
COMMENT_TEXT = """
Привет! Ты попал в чат Добродея.
Прочитай правила прежде чем общаться тут
"""
RULES_URL = "https://t.me/dobr0deichat/4900"


async def reply_to_channel_post(update: Update, context: ContextTypes.DEFAULT_TYPE):

    # Проверяем что сообщение это именно пост из НАШЕГО канала
    # Бот будет игнорировать все остальные сообщения и репосты из других каналов
    if not update.effective_message.forward_origin:
        return
    
    if update.effective_message.forward_origin.type != "channel":
        return
    
    channel_username = update.effective_message.forward_origin.chat.username
    if channel_username != YOUR_CHANNEL_USERNAME.removeprefix("@"):
        return

    # Небольшая задержка чтобы бот гарантированно был первым комментатором
    await asyncio.sleep(1)

    # Создаём кнопку
    keyboard = [[InlineKeyboardButton("📜 Правила чата", url=RULES_URL)]]
    reply_markup = InlineKeyboardMarkup(keyboard)

    # Отвечаем на пост из канала
    bot_message = await update.effective_message.reply_text(
        text=COMMENT_TEXT,
        reply_markup=reply_markup,
        disable_web_page_preview=True
    )

    # ✅ Опционально: автоматически закрепляем комментарий бота под постом
    await bot_message.pin(disable_notification=True)


def main():
    application = Application.builder().token(BOT_TOKEN).build()
    application.add_handler(MessageHandler(filters.ALL, reply_to_channel_post))
    application.run_polling()


if __name__ == "__main__":
    main()