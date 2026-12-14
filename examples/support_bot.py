from bauson import BotClient, filters

TOKEN = "YOUR_BOT_TOKEN"
CHAT_ID = 123456789

bot = BotClient(TOKEN)


@bot.on_update(filters.private() & filters.command("start"))
async def start(update):
    await bot.send_message(
        "سلام! پیام یا فایل خودت رو بفرست تا برای پشتیبانی ارسال کنم.\nبرای لغو /cancel رو بزن."
    )


@bot.on_update(filters.private() & filters.command("cancel"))
async def cancel(update):
    await bot.send_message("ارسال پیام به پشتیبانی لغو شد.")


@bot.on_update(filters.private())
async def forward_to_support(update):
    if update.text and update.text.startswith("/"):
        return

    user = update.author
    header = (
        f"پیام جدید پشتیبانی\n"
        f"نام: {user.full_name}\n"
        f"شناسه: {user.id}\n"
        f"آیدی: @{user.username or 'ندارد'}"
    )
    await bot.send_message(header, chat_id=CHAT_ID)

    if update.text:
        await bot.send_message(update.text, chat_id=CHAT_ID)
    elif update.photo:
        await bot.send_photo(update.photo[-1].id, chat_id=CHAT_ID, caption=update.caption)
    elif update.document:
        await bot.send_document(update.document.id, chat_id=CHAT_ID, caption=update.caption)
    elif update.video:
        await bot.send_video(update.video.id, chat_id=CHAT_ID, caption=update.caption)
    elif update.audio:
        await bot.send_audio(update.audio.id, chat_id=CHAT_ID, caption=update.caption)
    elif update.voice:
        await bot.send_voice(update.voice.id, chat_id=CHAT_ID)
    elif update.animation:
        await bot.send_animation(update.animation.id, chat_id=CHAT_ID, caption=update.caption)
    elif update.sticker:
        await bot.send_message("کاربر یک استیکر فرستاده است.", chat_id=CHAT_ID)
    else:
        await bot.send_message("یک پیام با نوع پشتیبانی‌نشده دریافت شد.", chat_id=CHAT_ID)

    await bot.send_message("پیامت به پشتیبانی ارسال شد.")


bot.run()
