import os
from telegram import Update
from telegram.ext import (
    Application,
    ChatMemberHandler,
    ContextTypes
)

TOKEN = os.environ["TELEGRAM_BOT_TOKEN"]
CHANNEL_ID = os.environ["CHANNEL_ID"]


async def new_member(update: Update, context: ContextTypes.DEFAULT_TYPE):

    event = update.chat_member

    if not event:
        return

    old = event.old_chat_member.status
    new = event.new_chat_member.status

    if old in ("left", "kicked") and new in (
        "member", "administrator", "creator"
    ):

        user = event.new_chat_member.user

        username = (
            f"@{user.username}"
            if user.username else "Not available"
        )

        message = (
            "🎉 NEW MEMBER JOINED!\n\n"
            f"👤 Name: {user.full_name}\n"
            f"🔗 Username: {username}\n"
            f"🆔 ID: {user.id}\n\n"
            "💜 Welcome to VANDRUXG'S GIVEAWAY!"
        )

        await context.bot.send_message(
            chat_id=CHANNEL_ID,
            text=message
        )


def main():
    app = Application.builder().token(TOKEN).build()

    app.add_handler(
        ChatMemberHandler(
            new_member,
            ChatMemberHandler.CHAT_MEMBER
        )
    )

    app.run_polling(
        allowed_updates=["chat_member"]
    )


if __name__ == "__main__":
    main()
