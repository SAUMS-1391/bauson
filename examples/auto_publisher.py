from bauson import BotClient, filters
from bauson.keyboards import InLine, InLineButton, InLineRow

TOKEN = "YOUR_BOT_TOKEN"
CHAT_ID = "@YOUR_CHANNEL"

bot = BotClient(TOKEN)
pending_posts = {}


@bot.on_update(filters.private() & filters.command("start"))
async def start(update):
    await bot.send_message("متن پستت رو بفرست تا پیش‌نمایش بدم. برای لغو /cancel رو بزن.")


@bot.on_update(filters.private() & filters.command("cancel"))
async def cancel(update):
    pending_posts.pop(update.user_id, None)
    await bot.send_message("پیش‌نویس پاک شد.")


@bot.on_update(filters.private() & filters.text())
async def preview(update):
    if update.text.startswith("/"):
        return

    pending_posts[update.user_id] = update.text
    markup = InLine(InLineRow(
        InLineButton("انتشار", callback_data="publish"),
        InLineButton("لغو", callback_data="discard")
    ))
    await bot.send_message(f"پیش‌نمایش پست:\n\n{update.text}", markup=markup)


@bot.on_update(lambda update: update.callback_query is not None)
async def publish(update):
    query = update.callback_query
    user_id = query.from_user.id
    post = pending_posts.get(user_id)

    if query.data == "discard":
        pending_posts.pop(user_id, None)
        await bot.answer_callback_query(query.id, "پیش‌نویس حذف شد.")
        return

    if query.data != "publish" or post is None:
        await bot.answer_callback_query(query.id, "پیش‌نویسی برای انتشار وجود ندارد.")
        return

    try:
        await bot.send_message(post, chat_id=CHAT_ID)
        pending_posts.pop(user_id, None)
        await bot.answer_callback_query(query.id, "پست منتشر شد.")
        await bot.send_message("پستت با موفقیت منتشر شد.", chat_id=user_id)
    except Exception as error:
        await bot.answer_callback_query(query.id, "انتشار انجام نشد.")
        await bot.send_message(f"خطا در انتشار: {error}", chat_id=user_id)


bot.run()
