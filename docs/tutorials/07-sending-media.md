# 07. Sending Media

Bauson clients provide helpers for sending common media types. The exact API fields differ between messengers, but the basic workflow is similar.

## Supported Media Helpers

The current platform clients expose methods such as:

| Method | Purpose |
| --- | --- |
| `send_photo()` | Send a photo |
| `send_video()` | Send a video |
| `send_audio()` | Send an audio file |
| `send_document()` | Send a document |
| `send_animation()` | Send an animation where supported |
| `send_voice()` | Send a voice message where supported |
| `send_sticker()` | Send a sticker where supported |
| `send_media_group()` | Send a group of media where supported |

Not every method is available on every platform, and some methods accept different optional arguments. Confirm support in the API reference.

## Send a Local Photo

For a local file path, set `is_local_file=True`.

```python
await bot.send_photo(
    file="images/welcome.jpg",
    chat_id=chat_id,
    caption="Welcome!",
    is_local_file=True,
)
```

The local file must exist and be accessible to the process running the bot.

## Send a Photo by File ID

If the platform has already provided a reusable file identifier, pass it as the file value:

```python
await bot.send_photo(
    file="PLATFORM_FILE_ID",
    chat_id=chat_id,
    caption="A previously uploaded photo",
)
```

File identifiers are platform-specific. Do not assume that a file ID from one messenger can be reused on another.

## Send a Document

```python
await bot.send_document(
    file="files/guide.pdf",
    chat_id=chat_id,
    caption="Here is the guide.",
    is_local_file=True,
)
```

## Send a Video

```python
await bot.send_video(
    file="videos/demo.mp4",
    chat_id=chat_id,
    caption="Product demonstration",
    is_local_file=True,
)
```

## Send Audio

```python
await bot.send_audio(
    file="audio/intro.mp3",
    chat_id=chat_id,
    caption="Introduction",
    is_local_file=True,
)
```

## Use a Platform-Neutral Handler

The following example responds to a text command and sends a local image:

```python
@bot.on_update(filters.command("picture"))
async def send_picture(update):
    await bot.send_photo(
        file="images/example.jpg",
        chat_id=update.chat_id,
        caption="An example image",
        is_local_file=True,
    )
```

The code assumes the selected platform implements `send_photo()` with the shown arguments.

## Receive Media

Incoming updates can expose media through properties such as `photo`, `video`, `audio`, `voice`, and `document`.

```python
@bot.on_update(filters.photo())
async def photo_received(update):
    await bot.reply("I received a photo.")
```

To work with the media itself, inspect the relevant model in the selected platform's `models` module. File metadata and download paths are not identical across messengers.

## Downloading Files

The clients expose file-related methods such as `get_file()` and `download_file()` where implemented. The file object and download URL workflow depend on the platform.

Do not treat a remote file ID, a local path, and a download URL as interchangeable values. Consult the method and model references for the correct flow.

## File Handling Guidelines

- Use local paths only for files that the bot process is allowed to read.
- Keep uploaded files in a controlled application directory.
- Validate filenames and destinations when processing user uploads.
- Avoid trusting user-supplied paths.
- Check the platform support table before using optional media features.

## Next Step

Continue to [Keyboards](08-keyboards.md) to add buttons and structured choices to your bot messages.
