import os
from telegram import Update
from telegram.ext import Application, MessageHandler, ContextTypes, filters

BOT_TOKEN = os.getenv("BOT_TOKEN", "").strip()


async def welcome_members(update: Update, context: ContextTypes.DEFAULT_TYPE):
    msg = update.effective_message
    if not msg or not msg.new_chat_members:
        return

    for member in msg.new_chat_members:
        if member.is_bot:
            continue
        await msg.reply_text(f"வணக்கம் {member.full_name}! குரூப்பிற்கு வரவேற்கிறோம்.")


def main():
    if not BOT_TOKEN:
        raise RuntimeError("BOT_TOKEN environment variable missing! Render Environment-ல் சேர்க்கவும்.")

    print("Bot starting...")
    app = Application.builder().token(BOT_TOKEN).build()
    app.add_handler(MessageHandler(filters.StatusUpdate.NEW_CHAT_MEMBERS, welcome_members))
    app.run_polling(drop_pending_updates=True)


if __name__ == "__main__":
    main()
