
import os
import logging

from telegram import Update
from telegram.ext import (
    Application,
    ChatMemberHandler,
    ContextTypes
)

logging.basicConfig(level=logging.INFO)

TOKEN = os.environ["TELEGRAM_BOT_TOKEN"]
CHANNEL_ID = os.environ["CHANNEL_ID"]


async def member_update(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE
):
    event = update.chat_member

    if not event:
        return

    old = event.old_chat_member.status
    new = event.new_chat_member.status

    user = event.new_chat_member.user

    username = (
        f"@{user.username}"
        if user.username else "Not available"
    )

    if old in ("left", "kicked") and new in (
        "member", "administrator", "creator"
    ):
        message = (
            "🎉 NEW MEMBER JOINED!\n\n"
            f"👤 Name: {user.full_name}\n"
            f"🔗 Username: {username}\n"
            f"🆔 ID: {user.id}\n\n"
            "💜 Welcome to VANDRUXG'S GIVEAWAY!"
        )

    elif old in (
        "member", "administrator", "creator"
    ) and new in ("left", "kicked"):

        message = (
            "👋 MEMBER LEFT!\n\n"
            f"👤 Name: {user.full_name}\n"
            f"🔗 Username: {username}\n"
            f"🆔 ID: {user.id}"
        )

    else:
        return

    await context.bot.send_message(
        chat_id=CHANNEL_ID,
        text=message
    )


def main():
    app = Application.builder().token(TOKEN).build()

    app.add_handler(
        ChatMemberHandler(
            member_update,
            ChatMemberHandler.CHAT_MEMBER
        )
    )

    app.run_polling(
        allowed_updates=["chat_member"]
    )


if __name__ == "__main__":
    main()

