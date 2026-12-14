from bauson import BotClient, filters
from sqlthon import Connect, Field
from sqlthon.keywords import INT, STR, PRIMARY_KEY

TOKEN = "YOUR_BOT_TOKEN"

bot = BotClient(TOKEN)
database = Connect("group_manager.db")

if not database.exist_table("groups"):
    database.add_table(
        "groups",
        ("chat_id", INT, [PRIMARY_KEY]),
        ("warning_limit", INT),
        ("welcome_text", STR),
        ("goodbye_text", STR)
    )

if not database.exist_table("warnings"):
    database.add_table(
        "warnings",
        ("chat_id", INT),
        ("user_id", INT),
        ("count", INT)
    )


def get_group(chat_id):
    rows = database.find_record(
        "groups",
        condition=Field("chat_id") == chat_id
    )
    if rows:
        return rows[0]

    database.add_record(
        "groups",
        (chat_id, 3, "سلام {name}، خوش اومدی!", "{name} از گروه خارج شد.")
    )
    database.save_to_database()
    return database.find_record(
        "groups",
        condition=Field("chat_id") == chat_id
    )[0]


async def is_admin(update):
    if update.chat_type == "private":
        return False
    member = await bot.get_chat_member(update.user_id, update.chat_id)
    return member.status in ("administrator", "creator")


async def get_target(update):
    if update.reply_to_message is None:
        await bot.send_message("برای این دستور باید روی پیام کاربر ریپلای کنی.")
        return None
    return update.reply_to_message.author.id


@bot.on_update(filters.group() & filters.text())
async def manage(update):
    if not await is_admin(update):
        return

    text = (update.text or "").strip()
    chat_id = update.chat_id
    settings = get_group(chat_id)

    if text == "سکوت":
        user_id = await get_target(update)
        if user_id:
            await bot.restrict_member(user_id, chat_id, can_send_messages=False)
            await bot.send_message("کاربر ساکت شد.")

    elif text == "رفع سکوت":
        user_id = await get_target(update)
        if user_id:
            await bot.restrict_member(
                user_id, chat_id,
                can_send_messages=True,
                can_send_audios=True,
                can_send_documents=True,
                can_send_photos=True,
                can_send_videos=True,
                can_send_video_notes=True,
                can_send_voice_notes=True,
                can_send_polls=True,
                can_send_other_messages=True,
                can_add_web_page_previews=True
            )
            await bot.send_message("محدودیت کاربر برداشته شد.")

    elif text == "بن":
        user_id = await get_target(update)
        if user_id:
            await bot.ban_member(user_id, chat_id)
            await bot.send_message("کاربر مسدود شد.")

    elif text == "رفع بن":
        user_id = await get_target(update)
        if user_id:
            await bot.unban_member(user_id, chat_id, only_if_banned=True)
            await bot.send_message("مسدودیت کاربر برداشته شد.")

    elif text == "اخطار":
        user_id = await get_target(update)
        if user_id:
            condition = (Field("chat_id") == chat_id) & (Field("user_id") == user_id)
            rows = database.find_record("warnings", condition=condition)
            count = rows[0][2] + 1 if rows else 1
            if rows:
                database.edit_record("warnings", {"count": count}, condition=condition)
            else:
                database.add_record("warnings", (chat_id, user_id, count))
            database.save_to_database()
            if count >= settings[1]:
                await bot.ban_member(user_id, chat_id)
                database.delete_record("warnings", condition=condition)
                database.save_to_database()
                await bot.send_message("تعداد اخطارها به حد مجاز رسید؛ کاربر مسدود شد.")
            else:
                await bot.send_message(f"کاربر اخطار گرفت. ({count}/{settings[1]})")

    elif text == "رفع اخطار":
        user_id = await get_target(update)
        if user_id:
            condition = (Field("chat_id") == chat_id) & (Field("user_id") == user_id)
            database.delete_record("warnings", condition=condition)
            database.save_to_database()
            await bot.send_message("اخطارهای کاربر پاک شد.")

    elif text.startswith("تنظیم اخطار "):
        try:
            limit = int(text.split(maxsplit=2)[2])
            if limit < 1:
                raise ValueError
            database.edit_record(
                "groups", {"warning_limit": limit},
                condition=Field("chat_id") == chat_id
            )
            database.save_to_database()
            await bot.send_message(f"حد اخطار روی {limit} تنظیم شد.")
        except (ValueError, IndexError):
            await bot.send_message("نمونه: تنظیم اخطار 3")

    elif text.startswith("تنظیم متن خوشامدگویی "):
        value = text.removeprefix("تنظیم متن خوشامدگویی ").strip()
        database.edit_record(
            "groups", {"welcome_text": value},
            condition=Field("chat_id") == chat_id
        )
        database.save_to_database()
        await bot.send_message("متن خوشامدگویی ذخیره شد. از {name} برای نام کاربر استفاده کن.")

    elif text.startswith("تنظیم متن خداحافظی "):
        value = text.removeprefix("تنظیم متن خداحافظی ").strip()
        database.edit_record(
            "groups", {"goodbye_text": value},
            condition=Field("chat_id") == chat_id
        )
        database.save_to_database()
        await bot.send_message("متن خداحافظی ذخیره شد. از {name} برای نام کاربر استفاده کن.")


@bot.on_update(filters.group() & filters.new_member())
async def welcome(update):
    settings = get_group(update.chat_id)
    for user in update.new_chat_members:
        await bot.send_message(settings[2].format(name=user.full_name or "دوست من"))


@bot.on_update(filters.group() & filters.left_member())
async def goodbye(update):
    settings = get_group(update.chat_id)
    user = update.left_chat_member
    await bot.send_message(settings[3].format(name=user.full_name or "کاربر"))


bot.run()
