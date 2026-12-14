from pathlib import Path
from bauson import BotClient, filters

TOKEN = "YOUR_BOT_TOKEN"
DOWNLOAD_DIR = Path("downloads")

bot = BotClient(TOKEN)
DOWNLOAD_DIR.mkdir(exist_ok=True)


@bot.on_update(
    filters.document() | filters.photo() | filters.video() |
    filters.audio() | filters.voice() | filters.animation() | filters.sticker()
)
async def download(update):
    media = None
    name = "file"

    if update.document:
        media = update.document
        name = media.name or "document"
    elif update.photo:
        media = update.photo[-1]
        name = "photo.jpg"
    elif update.video:
        media = update.video
        name = "video.mp4"
    elif update.audio:
        media = update.audio
        name = media.name or "audio"
    elif update.voice:
        media = update.voice
        name = "voice.ogg"
    elif update.animation:
        media = update.animation
        name = "animation.mp4"
    elif update.sticker:
        media = update.sticker
        name = "sticker.webp"

    if media is None or not media.id:
        await bot.send_message("این نوع فایل قابل دانلود نیست.")
        return

    safe_name = Path(name).name
    destination = DOWNLOAD_DIR / f"{update.message_id}_{safe_name}"

    try:
        await bot.send_message("دارم فایل رو دانلود می‌کنم...")
        path = await bot.download_file(media.id, destination)
        await bot.send_document(str(path), caption="دانلود شد ✅", is_local_file=True)
    except Exception as error:
        await bot.send_message(f"دانلود فایل انجام نشد: {error}")


@bot.on_update(filters.text())
async def reject_text(update):
    await bot.send_message("فقط فایل بفرست؛ پیام متنی قابل قبول نیست.")


bot.run()
