## Table of Contents

| Model | Supported |
|---|---|
| [`Animation`](#animation) | Soroush |
| [`ApiResponse`](#apiresponse) | Bale, Rubika, Soroush |
| [`Audio`](#audio) | Bale, Soroush |
| [`AuxData`](#auxdata) | Rubika |
| [`Bot`](#bot) | Rubika |
| [`BotCommand`](#botcommand) | Rubika, Soroush |
| [`BotCommandScopeAllPrivateChats`](#botcommandscopeallprivatechats) | Soroush |
| [`BotCommandScopeChat`](#botcommandscopechat) | Soroush |
| [`BotCommandScopeDefault`](#botcommandscopedefault) | Soroush |
| [`BotDescription`](#botdescription) | Bale, Rubika |
| [`BotName`](#botname) | Bale, Rubika |
| [`BotShortDescription`](#botshortdescription) | Bale, Rubika |
| [`ButtonCalendar`](#buttoncalendar) | Rubika |
| [`ButtonLocation`](#buttonlocation) | Rubika |
| [`ButtonNumberPicker`](#buttonnumberpicker) | Rubika |
| [`ButtonSelection`](#buttonselection) | Rubika |
| [`ButtonSelectionItem`](#buttonselectionitem) | Rubika |
| [`ButtonStringPicker`](#buttonstringpicker) | Rubika |
| [`ButtonTextbox`](#buttontextbox) | Rubika |
| [`CallbackMessage`](#callbackmessage) | Bale, Rubika |
| [`CallbackQuery`](#callbackquery) | Bale, Rubika, Soroush |
| [`Chat`](#chat) | Bale, Rubika, Soroush |
| [`ChatAdministrator`](#chatadministrator) | Bale |
| [`ChatAdministratorsResponse`](#chatadministratorsresponse) | Bale |
| [`ChatFullInfo`](#chatfullinfo) | Bale |
| [`ChatFullInfoPhoto`](#chatfullinfophoto) | Bale |
| [`ChatFullInfoSelfAcceptedGiftTypes`](#chatfullinfoselfacceptedgifttypes) | Bale |
| [`ChatLocation`](#chatlocation) | Soroush |
| [`ChatMember`](#chatmember) | Bale, Rubika |
| [`ChatPermissions`](#chatpermissions) | Soroush |
| [`ChatPhoto`](#chatphoto) | Soroush |
| [`Contact`](#contact) | Bale, Rubika, Soroush |
| [`ContactMessage`](#contactmessage) | Rubika |
| [`CopyTextButton`](#copytextbutton) | Bale |
| [`Document`](#document) | Bale, Soroush |
| [`EditedMessage`](#editedmessage) | Bale, Rubika |
| [`Entities`](#entities) | Bale, Soroush |
| [`Entity`](#entity) | Bale |
| [`Event`](#event) | Rubika |
| [`EventData`](#eventdata) | Rubika |
| [`File`](#file) | Bale, Rubika, Soroush |
| [`FileInfo`](#fileinfo) | Rubika |
| [`ForwardedFrom`](#forwardedfrom) | Rubika |
| [`ForwardOrigin`](#forwardorigin) | Bale, Rubika |
| [`GetMeResponse`](#getmeresponse) | Bale, Rubika, Soroush |
| [`InlineMessage`](#inlinemessage) | Rubika |
| [`InlineQuery`](#inlinequery) | Rubika |
| [`InputMedia`](#inputmedia) | Soroush |
| [`InputMediaAnimation`](#inputmediaanimation) | Soroush |
| [`InputMediaAudio`](#inputmediaaudio) | Soroush |
| [`InputMediaDocument`](#inputmediadocument) | Soroush |
| [`InputMediaLivePhoto`](#inputmedialivephoto) | Soroush |
| [`InputMediaPhoto`](#inputmediaphoto) | Bale, Soroush |
| [`InputMediaVideo`](#inputmediavideo) | Soroush |
| [`InputSticker`](#inputsticker) | Bale |
| [`Invoice`](#invoice) | Bale |
| [`KeyboardButton`](#keyboardbutton) | Rubika |
| [`Keypad`](#keypad) | Rubika |
| [`KeypadRow`](#keypadrow) | Rubika |
| [`LabeledPrice`](#labeledprice) | Bale |
| [`LiveLocation`](#livelocation) | Rubika |
| [`Location`](#location) | Bale, Rubika, Soroush |
| [`MaskPosition`](#maskposition) | Soroush |
| [`Media`](#media) | Bale |
| [`Message`](#message) | Rubika, Soroush |
| [`MessageEntity`](#messageentity) | Soroush |
| [`MessageId`](#messageid) | Rubika, Soroush |
| [`MessageKeypadUpdate`](#messagekeypadupdate) | Rubika |
| [`MessageResponse`](#messageresponse) | Bale, Rubika, Soroush |
| [`MessageTextUpdate`](#messagetextupdate) | Rubika |
| [`Metadata`](#metadata) | Rubika |
| [`MetadataPart`](#metadatapart) | Rubika |
| [`PaymentStatus`](#paymentstatus) | Rubika |
| [`Photo`](#photo) | Bale, Soroush |
| [`PhotoSize`](#photosize) | Bale, Soroush |
| [`Poll`](#poll) | Rubika |
| [`PollStatus`](#pollstatus) | Rubika |
| [`PreCheckoutQuery`](#precheckoutquery) | Bale |
| [`ReplyMessage`](#replymessage) | Bale, Rubika |
| [`ResponseParameters`](#responseparameters) | Soroush |
| [`SendMediaGroupResult`](#sendmediagroupresult) | Bale, Soroush |
| [`SendMediaResult`](#sendmediaresult) | Bale, Rubika, Soroush |
| [`Sticker`](#sticker) | Bale, Rubika, Soroush |
| [`StickerSet`](#stickerset) | Soroush |
| [`SuccessfulPayment`](#successfulpayment) | Bale |
| [`Thumb`](#thumb) | Bale |
| [`Update`](#update) | Bale, Rubika, Soroush |
| [`UpdatesPage`](#updatespage) | Rubika |
| [`UploadResult`](#uploadresult) | Rubika |
| [`User`](#user) | Bale, Rubika, Soroush |
| [`UserProfilePhotos`](#userprofilephotos) | Soroush |
| [`Video`](#video) | Soroush |
| [`VideoNote`](#videonote) | Soroush |
| [`Voice`](#voice) | Bale, Soroush |
| [`WebAppData`](#webappdata) | Bale |
| [`WebhookInfo`](#webhookinfo) | Bale, Soroush |

# Models

Unified inventory of model classes declared in each platform's `models.py` file. A shared name appears once, while `Supported` records where that class is defined.

## How to Read the Model Tables

- `API value` means the source exposes the value from the platform payload without declaring a narrower Python type.
- `Derived` means Bauson creates, normalizes, aliases, or computes the attribute.
- `Optional` means the attribute may be absent from the incoming payload.
- `Dynamic` means the model preserves payload fields whose exact names depend on the API response.
- Nested model types identify the model class used by the source when normalizing that field.

These tables describe the model code in the supplied source archive. They do not claim that every platform returns every optional field.

## `Animation`

**Supported:** Soroush

### Soroush

**Source:** `bauson/soroush/models.py`.

| Field name | Required/Optional | Type | Default / behavior | Description |
|---|---|---|---|---|
| `*` | Dynamic | `API value` | Depends on the returned payload | This wrapper preserves platform response fields; the exact field names and values depend on the API response. |

## `ApiResponse`

**Supported:** Bale, Rubika, Soroush

### Bale

**Source:** `bauson/bale/models.py`.

| Field name | Required/Optional | Type | Default / behavior | Description |
|---|---|---|---|---|
| `ok` | Optional | `API value` | Available when supplied by the API | Whether the API operation succeeded. |
| `error_code` | Optional | `API value` | Available when supplied by the API | API error code, when returned. |
| `error_description` | Optional | `API value` | Available when supplied by the API | API error description, when returned. |

### Rubika

**Source:** `bauson/rubika/models.py`.

| Field name | Required/Optional | Type | Default / behavior | Description |
|---|---|---|---|---|
| `ok` | Derived | `bool` | Computed or normalized from the payload | Whether the API operation succeeded. |
| `description` | Derived | `API value` | Computed or normalized from the payload | Description text. |

### Soroush

**Source:** `bauson/soroush/models.py`.

| Field name | Required/Optional | Type | Default / behavior | Description |
|---|---|---|---|---|
| `ok` | Optional | `API value` | Available when supplied by the API | Whether the API operation succeeded. |
| `error_code` | Optional | `API value` | Available when supplied by the API | API error code, when returned. |
| `error_description` | Optional | `API value` | Available when supplied by the API | API error description, when returned. |
| `result` | Optional | `API value` | Available when supplied by the API | API result payload. |

## `Audio`

**Supported:** Bale, Soroush

### Bale

**Source:** `bauson/bale/models.py`.

| Field name | Required/Optional | Type | Default / behavior | Description |
|---|---|---|---|---|
| `id` | Optional | `API value` | Available when supplied by the API | Object identifier supplied by the platform. |
| `unique_id` | Optional | `API value` | Available when supplied by the API | Stable identifier for the object. |
| `duration` | Optional | `API value` | Available when supplied by the API | Media duration, when supplied. |
| `title` | Optional | `API value` | Available when supplied by the API | Title text. |
| `name` | Optional | `API value` | Available when supplied by the API | Name value supplied by the platform. |
| `mime_type` | Optional | `API value` | Available when supplied by the API | Platform-defined category for the associated mime. |
| `size` | Optional | `API value` | Available when supplied by the API | Size value supplied by the platform. |

### Soroush

**Source:** `bauson/soroush/models.py`.

| Field name | Required/Optional | Type | Default / behavior | Description |
|---|---|---|---|---|
| `*` | Dynamic | `API value` | Depends on the returned payload | This wrapper preserves platform response fields; the exact field names and values depend on the API response. |

## `AuxData`

**Supported:** Rubika

### Rubika

**Source:** `bauson/rubika/models.py`.

| Field name | Required/Optional | Type | Default / behavior | Description |
|---|---|---|---|---|
| `*` | Dynamic | `API value` | Depends on the returned payload | This wrapper preserves platform response fields; the exact field names and values depend on the API response. |

## `Bot`

**Supported:** Rubika

### Rubika

**Source:** `bauson/rubika/models.py`.

Bot profile returned by getMe.

| Field name | Required/Optional | Type | Default / behavior | Description |
|---|---|---|---|---|
| `avatar` | Derived | `File &#124; None` | `None` when the payload does not include the value | Avatar value supplied by the platform. |

## `BotCommand`

**Supported:** Rubika, Soroush

### Rubika

**Source:** `bauson/rubika/models.py`.

Command definition used by setCommands.

| Field name | Required/Optional | Type | Default / behavior | Description |
|---|---|---|---|---|
| `*` | Dynamic | `API value` | Depends on the returned payload | This wrapper preserves platform response fields; the exact field names and values depend on the API response. |

### Soroush

**Source:** `bauson/soroush/models.py`.

| Field name | Required/Optional | Type | Default / behavior | Description |
|---|---|---|---|---|
| `command` | Optional | `API value` | Available when supplied by the API | Command value supplied by the platform. |
| `description` | Optional | `API value` | Available when supplied by the API | Description text. |

## `BotCommandScopeAllPrivateChats`

**Supported:** Soroush

### Soroush

**Source:** `bauson/soroush/models.py`.

| Field name | Required/Optional | Type | Default / behavior | Description |
|---|---|---|---|---|
| `*` | Dynamic | `API value` | Depends on the returned payload | This wrapper preserves platform response fields; the exact field names and values depend on the API response. |

## `BotCommandScopeChat`

**Supported:** Soroush

### Soroush

**Source:** `bauson/soroush/models.py`.

| Field name | Required/Optional | Type | Default / behavior | Description |
|---|---|---|---|---|
| `*` | Dynamic | `API value` | Depends on the returned payload | This wrapper preserves platform response fields; the exact field names and values depend on the API response. |

## `BotCommandScopeDefault`

**Supported:** Soroush

### Soroush

**Source:** `bauson/soroush/models.py`.

| Field name | Required/Optional | Type | Default / behavior | Description |
|---|---|---|---|---|
| `*` | Dynamic | `API value` | Depends on the returned payload | This wrapper preserves platform response fields; the exact field names and values depend on the API response. |

## `BotDescription`

**Supported:** Bale, Rubika

### Bale

**Source:** `bauson/bale/models.py`.

| Field name | Required/Optional | Type | Default / behavior | Description |
|---|---|---|---|---|
| `ok` | Optional | `API value` | Available when supplied by the API | Whether the API operation succeeded. |
| `value` | Optional | `API value` | Available when supplied by the API | Wrapped value returned by the platform. |
| `error_code` | Optional | `API value` | Available when supplied by the API | API error code, when returned. |
| `error_description` | Optional | `API value` | Available when supplied by the API | API error description, when returned. |

### Rubika

**Source:** `bauson/rubika/models.py`.

| Field name | Required/Optional | Type | Default / behavior | Description |
|---|---|---|---|---|
| `value` | Derived | `API value` | Computed or normalized from the payload | Wrapped value returned by the platform. |

## `BotName`

**Supported:** Bale, Rubika

### Bale

**Source:** `bauson/bale/models.py`.

| Field name | Required/Optional | Type | Default / behavior | Description |
|---|---|---|---|---|
| `ok` | Optional | `API value` | Available when supplied by the API | Whether the API operation succeeded. |
| `value` | Optional | `API value` | Available when supplied by the API | Wrapped value returned by the platform. |
| `error_code` | Optional | `API value` | Available when supplied by the API | API error code, when returned. |
| `error_description` | Optional | `API value` | Available when supplied by the API | API error description, when returned. |

### Rubika

**Source:** `bauson/rubika/models.py`.

| Field name | Required/Optional | Type | Default / behavior | Description |
|---|---|---|---|---|
| `value` | Derived | `API value` | Computed or normalized from the payload | Wrapped value returned by the platform. |

## `BotShortDescription`

**Supported:** Bale, Rubika

### Bale

**Source:** `bauson/bale/models.py`.

| Field name | Required/Optional | Type | Default / behavior | Description |
|---|---|---|---|---|
| `ok` | Optional | `API value` | Available when supplied by the API | Whether the API operation succeeded. |
| `value` | Optional | `API value` | Available when supplied by the API | Wrapped value returned by the platform. |
| `error_code` | Optional | `API value` | Available when supplied by the API | API error code, when returned. |
| `error_description` | Optional | `API value` | Available when supplied by the API | API error description, when returned. |

### Rubika

**Source:** `bauson/rubika/models.py`.

| Field name | Required/Optional | Type | Default / behavior | Description |
|---|---|---|---|---|
| `value` | Derived | `API value` | Computed or normalized from the payload | Wrapped value returned by the platform. |

## `ButtonCalendar`

**Supported:** Rubika

### Rubika

**Source:** `bauson/rubika/models.py`.

| Field name | Required/Optional | Type | Default / behavior | Description |
|---|---|---|---|---|
| `type` | Derived | `ButtonCalendarTypeEnum &#124; None` | `None` when the payload does not include the value | Platform-defined type or category. |

## `ButtonLocation`

**Supported:** Rubika

### Rubika

**Source:** `bauson/rubika/models.py`.

| Field name | Required/Optional | Type | Default / behavior | Description |
|---|---|---|---|---|
| `type` | Derived | `ButtonLocationTypeEnum &#124; None` | `None` when the payload does not include the value | Platform-defined type or category. |
| `default_pointer_location` | Derived | `Location &#124; None` | `None` when the payload does not include the value | Default pointer location value supplied by the platform. |
| `default_map_location` | Derived | `Location &#124; None` | `None` when the payload does not include the value | Default map location value supplied by the platform. |

## `ButtonNumberPicker`

**Supported:** Rubika

### Rubika

**Source:** `bauson/rubika/models.py`.

| Field name | Required/Optional | Type | Default / behavior | Description |
|---|---|---|---|---|
| `*` | Dynamic | `API value` | Depends on the returned payload | This wrapper preserves platform response fields; the exact field names and values depend on the API response. |

## `ButtonSelection`

**Supported:** Rubika

### Rubika

**Source:** `bauson/rubika/models.py`.

| Field name | Required/Optional | Type | Default / behavior | Description |
|---|---|---|---|---|
| `search_type` | Derived | `ButtonSelectionSearchEnum &#124; None` | `None` when the payload does not include the value | Platform-defined category for the associated search. |
| `get_type` | Derived | `ButtonSelectionGetEnum &#124; None` | `None` when the payload does not include the value | Platform-defined category for the associated get. |
| `items` | Derived | `list[ButtonSelectionItem]` | Computed or normalized from the payload | Items included in the selection or collection. |

## `ButtonSelectionItem`

**Supported:** Rubika

### Rubika

**Source:** `bauson/rubika/models.py`.

| Field name | Required/Optional | Type | Default / behavior | Description |
|---|---|---|---|---|
| `type` | Derived | `ButtonSelectionTypeEnum &#124; None` | `None` when the payload does not include the value | Platform-defined type or category. |

## `ButtonStringPicker`

**Supported:** Rubika

### Rubika

**Source:** `bauson/rubika/models.py`.

| Field name | Required/Optional | Type | Default / behavior | Description |
|---|---|---|---|---|
| `*` | Dynamic | `API value` | Depends on the returned payload | This wrapper preserves platform response fields; the exact field names and values depend on the API response. |

## `ButtonTextbox`

**Supported:** Rubika

### Rubika

**Source:** `bauson/rubika/models.py`.

| Field name | Required/Optional | Type | Default / behavior | Description |
|---|---|---|---|---|
| `type_line` | Derived | `ButtonTextboxTypeLineEnum &#124; None` | `None` when the payload does not include the value | Type line value supplied by the platform. |
| `type_keypad` | Derived | `ButtonTextboxTypeKeypadEnum &#124; None` | `None` when the payload does not include the value | Type keypad value supplied by the platform. |

## `CallbackMessage`

**Supported:** Bale, Rubika

### Bale

**Source:** `bauson/bale/models.py`.

| Field name | Required/Optional | Type | Default / behavior | Description |
|---|---|---|---|---|
| `message_id` | Optional | `API value` | Available when supplied by the API | Identifier of the message. |
| `date` | Optional | `API value` | Available when supplied by the API | Date or timestamp associated with the object. |
| `text` | Optional | `API value` | Available when supplied by the API | Text content associated with the message or update. |
| `author` | Derived | `User` | Computed or normalized from the payload | User or sender object associated with the message. |
| `chat` | Derived | `Chat` | Computed or normalized from the payload | Chat object associated with the message. |

### Rubika

**Source:** `bauson/rubika/models.py`.

Bale-compatible name for the message attached to a callback query.

| Field name | Required/Optional | Type | Default / behavior | Description |
|---|---|---|---|---|
| `metadata` | Derived | `Metadata &#124; None` | `None` when the payload does not include the value | Platform-specific metadata attached to the object. |
| `sender_type` | Derived | `MessageSenderEnum &#124; None` | `None` when the payload does not include the value | Platform-defined category for the associated sender. |
| `author` | Derived | `User &#124; None` | `None` when the payload does not include the value | User or sender object associated with the message. |
| `chat` | Derived | `Chat` | Computed or normalized from the payload | Chat object associated with the message. |
| `caption` | Derived | `API value &#124; None` | `None` when the payload does not include the value | Caption associated with a media message. |
| `chat_id` | Derived | `API value` | Computed or normalized from the payload | Identifier of the chat associated with the object. |
| `user_id` | Derived | `API value` | Computed or normalized from the payload | Identifier of the user associated with the object. |
| `chat_type` | Derived | `API value` | Computed or normalized from the payload | Platform-defined chat type. |
| `message_id` | Derived | `API value` | Computed or normalized from the payload | Identifier of the message. |
| `reply_to_message` | Derived | `API value` | Computed or normalized from the payload | Original message being replied to, when present. |

## `CallbackQuery`

**Supported:** Bale, Rubika, Soroush

### Bale

**Source:** `bauson/bale/models.py`.

| Field name | Required/Optional | Type | Default / behavior | Description |
|---|---|---|---|---|
| `id` | Optional | `API value` | Available when supplied by the API | Object identifier supplied by the platform. |
| `data` | Optional | `API value` | Available when supplied by the API | Data value supplied by the platform. |
| `chat_instance` | Optional | `API value` | Available when supplied by the API | Chat instance value supplied by the platform. |
| `message` | Derived | `CallbackMessage` | Computed or normalized from the payload | Message value supplied by the platform. |
| `author` | Derived | `User` | Computed or normalized from the payload | User or sender object associated with the message. |
| `from_user` | Optional | `API value` | Available when supplied by the API | User object representing the sender. |

### Rubika

**Source:** `bauson/rubika/models.py`.

Bauson-style callback query normalized from Rubika inline-message updates.

| Field name | Required/Optional | Type | Default / behavior | Description |
|---|---|---|---|---|
| `id` | Optional | `API value` | Available when supplied by the API | Object identifier supplied by the platform. |
| `data` | Optional | `API value` | Available when supplied by the API | Data value supplied by the platform. |
| `from_user` | Derived | `User &#124; None` | `None` when the payload does not include the value | User object representing the sender. |
| `author` | Derived | `User &#124; None` | `None` when the payload does not include the value | User or sender object associated with the message. |
| `message` | Derived | `CallbackMessage &#124; None` | `None` when the payload does not include the value | Message value supplied by the platform. |
| `chat_instance` | Derived | `API value &#124; None` | `None` when the payload does not include the value | Chat instance value supplied by the platform. |
| `inline_message` | Derived | `InlineMessage &#124; None` | `None` when the payload does not include the value | Inline message value supplied by the platform. |

### Soroush

**Source:** `bauson/soroush/models.py`.

| Field name | Required/Optional | Type | Default / behavior | Description |
|---|---|---|---|---|
| `id` | Optional | `API value` | Available when supplied by the API | Object identifier supplied by the platform. |
| `author` | Derived | `User` | Computed or normalized from the payload | User or sender object associated with the message. |
| `from_user` | Derived | `User` | Computed or normalized from the payload | User object representing the sender. |
| `message` | Derived | `Message &#124; None` | `None` when the payload does not include the value | Message value supplied by the platform. |
| `inline_message_id` | Optional | `API value` | Available when supplied by the API | Identifier for the associated inline message. |
| `data` | Optional | `API value` | Available when supplied by the API | Data value supplied by the platform. |
| `game_short_name` | Optional | `API value` | Available when supplied by the API | Game short name value supplied by the platform. |

## `Chat`

**Supported:** Bale, Rubika, Soroush

### Bale

**Source:** `bauson/bale/models.py`.

| Field name | Required/Optional | Type | Default / behavior | Description |
|---|---|---|---|---|
| `id` | Optional | `API value` | Available when supplied by the API | Object identifier supplied by the platform. |
| `type` | Optional | `API value` | Available when supplied by the API | Platform-defined type or category. |
| `username` | Optional | `API value` | Available when supplied by the API | Username value, when available. |
| `first_name` | Optional | `API value` | Available when supplied by the API | First name, when available. |
| `last_name` | Optional | `API value` | Available when supplied by the API | Last name, when available. |
| `full_name` | Optional | `API value` | Available when supplied by the API | Name composed from the first and last name. |
| `title` | Optional | `API value` | Available when supplied by the API | Title text. |
| `reply_to_message` | Derived | `ReplyMessage &#124; None` | `None` when the payload does not include the value | Original message being replied to, when present. |

### Rubika

**Source:** `bauson/rubika/models.py`.

Chat fields: chat_id, chat_type, user_id, first_name, last_name, title and username.

| Field name | Required/Optional | Type | Default / behavior | Description |
|---|---|---|---|---|
| `chat_type` | Derived | `ChatTypeEnum &#124; None` | `None` when the payload does not include the value | Platform-defined chat type. |
| `id` | Derived | `API value` | Computed or normalized from the payload | Object identifier supplied by the platform. |
| `type` | Derived | `API value` | Computed or normalized from the payload | Platform-defined type or category. |
| `chat_id` | Optional | `API value` | Read from the documented payload | Identifier of the chat associated with the object. |
| `user_id` | Optional | `API value` | Read from the documented payload | Identifier of the user associated with the object. |
| `first_name` | Optional | `API value` | Read from the documented payload | First name, when available. |
| `last_name` | Optional | `API value` | Read from the documented payload | Last name, when available. |
| `title` | Optional | `API value` | Read from the documented payload | Title text. |
| `username` | Optional | `API value` | Read from the documented payload | Username value, when available. |

### Soroush

**Source:** `bauson/soroush/models.py`.

| Field name | Required/Optional | Type | Default / behavior | Description |
|---|---|---|---|---|
| `id` | Optional | `API value` | Available when supplied by the API | Object identifier supplied by the platform. |
| `type` | Optional | `API value` | Available when supplied by the API | Platform-defined type or category. |
| `title` | Optional | `API value` | Available when supplied by the API | Title text. |
| `username` | Optional | `API value` | Available when supplied by the API | Username value, when available. |
| `first_name` | Optional | `API value` | Available when supplied by the API | First name, when available. |
| `last_name` | Optional | `API value` | Available when supplied by the API | Last name, when available. |
| `full_name` | Optional | `API value` | Available when supplied by the API | Name composed from the first and last name. |
| `photo` | Derived | `ChatPhoto &#124; None` | `None` when the payload does not include the value | Photo information associated with the message or object. |
| `pinned_message` | Derived | `Message &#124; None` | `None` when the payload does not include the value | Pinned message associated with the chat. |
| `permissions` | Derived | `ChatPermissions &#124; None` | `None` when the payload does not include the value | Chat permissions object. |
| `location` | Derived | `ChatLocation &#124; None` | `None` when the payload does not include the value | Location data associated with the object. |

## `ChatAdministrator`

**Supported:** Bale

### Bale

**Source:** `bauson/bale/models.py`.

| Field name | Required/Optional | Type | Default / behavior | Description |
|---|---|---|---|---|
| `status` | Optional | `API value` | Available when supplied by the API | Platform-defined status value. |
| `user` | Derived | `User` | Computed or normalized from the payload | User value supplied by the platform. |
| `is_anonymous` | Optional | `API value` | Available when supplied by the API | Whether the object is anonymous. |
| `can_be_edited` | Optional | `API value` | Available when supplied by the API | Whether the bot or user can be edited. |
| `can_manage_chat` | Optional | `API value` | Available when supplied by the API | Whether the bot or user can manage chat. |
| `can_delete_messages` | Optional | `API value` | Available when supplied by the API | Whether the bot or user can delete messages. |
| `can_manage_video_chats` | Optional | `API value` | Available when supplied by the API | Whether the bot or user can manage video chats. |
| `can_restrict_members` | Optional | `API value` | Available when supplied by the API | Whether the bot or user can restrict members. |
| `can_promote_members` | Optional | `API value` | Available when supplied by the API | Whether the bot or user can promote members. |
| `can_change_info` | Optional | `API value` | Available when supplied by the API | Whether the bot or user can change info. |
| `can_invite_users` | Optional | `API value` | Available when supplied by the API | Whether the bot or user can invite users. |
| `can_pin_messages` | Optional | `API value` | Available when supplied by the API | Whether the bot or user can pin messages. |
| `can_manage_topics` | Optional | `API value` | Available when supplied by the API | Whether the bot or user can manage topics. |

## `ChatAdministratorsResponse`

**Supported:** Bale

### Bale

**Source:** `bauson/bale/models.py`.

| Field name | Required/Optional | Type | Default / behavior | Description |
|---|---|---|---|---|
| `ok` | Optional | `API value` | Available when supplied by the API | Whether the API operation succeeded. |
| `administrators` | Derived | `list[ChatAdministrator]` | Computed or normalized from the payload | Administrators value supplied by the platform. |
| `error_code` | Optional | `API value` | Available when supplied by the API | API error code, when returned. |
| `error_description` | Optional | `API value` | Available when supplied by the API | API error description, when returned. |

## `ChatFullInfo`

**Supported:** Bale

### Bale

**Source:** `bauson/bale/models.py`.

| Field name | Required/Optional | Type | Default / behavior | Description |
|---|---|---|---|---|
| `ok` | Optional | `API value` | Available when supplied by the API | Whether the API operation succeeded. |
| `id` | Optional | `API value` | Available when supplied by the API | Object identifier supplied by the platform. |
| `type` | Optional | `API value` | Available when supplied by the API | Platform-defined type or category. |
| `title` | Optional | `API value` | Available when supplied by the API | Title text. |
| `username` | Optional | `API value` | Available when supplied by the API | Username value, when available. |
| `accent_color_id` | Optional | `API value` | Available when supplied by the API | Identifier for the associated accent color. |
| `max_reaction_count` | Optional | `API value` | Available when supplied by the API | Max reaction count value supplied by the platform. |
| `photo` | Derived | `ChatFullInfoPhoto` | Computed or normalized from the payload | Photo information associated with the message or object. |
| `accepted_gift_types` | Derived | `ChatFullInfoSelfAcceptedGiftTypes` | Computed or normalized from the payload | Accepted gift types value supplied by the platform. |
| `description` | Optional | `API value` | Available when supplied by the API | Description text. |
| `invite_link` | Optional | `API value` | Available when supplied by the API | Invite link value supplied by the platform. |
| `error_code` | Optional | `API value` | Available when supplied by the API | API error code, when returned. |
| `error_description` | Optional | `API value` | Available when supplied by the API | API error description, when returned. |
| `first_name` | Optional | `API value` | Available when supplied by the API | First name, when available. |
| `bio` | Optional | `API value` | Available when supplied by the API | Bio value supplied by the platform. |
| `linked_chat_id` | Optional | `API value` | Available when supplied by the API | Identifier for the associated linked chat. |

## `ChatFullInfoPhoto`

**Supported:** Bale

### Bale

**Source:** `bauson/bale/models.py`.

| Field name | Required/Optional | Type | Default / behavior | Description |
|---|---|---|---|---|
| `small_id` | Optional | `API value` | Available when supplied by the API | Identifier for the associated small. |
| `small_unique_id` | Optional | `API value` | Available when supplied by the API | Identifier for the associated small unique. |
| `big_id` | Optional | `API value` | Available when supplied by the API | Identifier for the associated big. |
| `big_unique_id` | Optional | `API value` | Available when supplied by the API | Identifier for the associated big unique. |

## `ChatFullInfoSelfAcceptedGiftTypes`

**Supported:** Bale

### Bale

**Source:** `bauson/bale/models.py`.

| Field name | Required/Optional | Type | Default / behavior | Description |
|---|---|---|---|---|
| `unlimited_gifts` | Optional | `API value` | Available when supplied by the API | Unlimited gifts value supplied by the platform. |
| `limited_gifts` | Optional | `API value` | Available when supplied by the API | Limited gifts value supplied by the platform. |
| `unique_gifts` | Optional | `API value` | Available when supplied by the API | Unique gifts value supplied by the platform. |
| `premium_subscription` | Optional | `API value` | Available when supplied by the API | Premium subscription value supplied by the platform. |

## `ChatLocation`

**Supported:** Soroush

### Soroush

**Source:** `bauson/soroush/models.py`.

| Field name | Required/Optional | Type | Default / behavior | Description |
|---|---|---|---|---|
| `*` | Dynamic | `API value` | Depends on the returned payload | This wrapper preserves platform response fields; the exact field names and values depend on the API response. |

## `ChatMember`

**Supported:** Bale, Rubika

### Bale

**Source:** `bauson/bale/models.py`.

| Field name | Required/Optional | Type | Default / behavior | Description |
|---|---|---|---|---|
| `ok` | Optional | `API value` | Available when supplied by the API | Whether the API operation succeeded. |
| `status` | Optional | `API value` | Available when supplied by the API | Platform-defined status value. |
| `user` | Derived | `User` | Computed or normalized from the payload | User value supplied by the platform. |
| `is_anonymous` | Optional | `API value` | Available when supplied by the API | Whether the object is anonymous. |
| `error_code` | Optional | `API value` | Available when supplied by the API | API error code, when returned. |
| `error_description` | Optional | `API value` | Available when supplied by the API | API error description, when returned. |

### Rubika

**Source:** `bauson/rubika/models.py`.

Rubika chat-member information model.

| Field name | Required/Optional | Type | Default / behavior | Description |
|---|---|---|---|---|
| `access_list` | Derived | `list[EnumChatAccess]` | Computed or normalized from the payload | List of chat access values. |

## `ChatPermissions`

**Supported:** Soroush

### Soroush

**Source:** `bauson/soroush/models.py`.

| Field name | Required/Optional | Type | Default / behavior | Description |
|---|---|---|---|---|
| `*` | Dynamic | `API value` | Depends on the returned payload | This wrapper preserves platform response fields; the exact field names and values depend on the API response. |

## `ChatPhoto`

**Supported:** Soroush

### Soroush

**Source:** `bauson/soroush/models.py`.

| Field name | Required/Optional | Type | Default / behavior | Description |
|---|---|---|---|---|
| `*` | Dynamic | `API value` | Depends on the returned payload | This wrapper preserves platform response fields; the exact field names and values depend on the API response. |

## `Contact`

**Supported:** Bale, Rubika, Soroush

### Bale

**Source:** `bauson/bale/models.py`.

| Field name | Required/Optional | Type | Default / behavior | Description |
|---|---|---|---|---|
| `phone_number` | Optional | `API value` | Available when supplied by the API | Phone number value supplied by the platform. |
| `first_name` | Optional | `API value` | Available when supplied by the API | First name, when available. |
| `last_name` | Optional | `API value` | Available when supplied by the API | Last name, when available. |
| `user_id` | Optional | `API value` | Available when supplied by the API | Identifier of the user associated with the object. |

### Rubika

**Source:** `bauson/rubika/models.py`.

Bale-compatible model name for Rubika's ContactMessage payload.

| Field name | Required/Optional | Type | Default / behavior | Description |
|---|---|---|---|---|
| `*` | Dynamic | `API value` | Depends on the returned payload | This wrapper preserves platform response fields; the exact field names and values depend on the API response. |

### Soroush

**Source:** `bauson/soroush/models.py`.

| Field name | Required/Optional | Type | Default / behavior | Description |
|---|---|---|---|---|
| `*` | Dynamic | `API value` | Depends on the returned payload | This wrapper preserves platform response fields; the exact field names and values depend on the API response. |

## `ContactMessage`

**Supported:** Rubika

### Rubika

**Source:** `bauson/rubika/models.py`.

| Field name | Required/Optional | Type | Default / behavior | Description |
|---|---|---|---|---|
| `*` | Dynamic | `API value` | Depends on the returned payload | This wrapper preserves platform response fields; the exact field names and values depend on the API response. |

## `CopyTextButton`

**Supported:** Bale

### Bale

**Source:** `bauson/bale/models.py`.

| Field name | Required/Optional | Type | Default / behavior | Description |
|---|---|---|---|---|
| `text` | Optional | `API value` | Available when supplied by the API | Text content associated with the message or update. |

## `Document`

**Supported:** Bale, Soroush

### Bale

**Source:** `bauson/bale/models.py`.

| Field name | Required/Optional | Type | Default / behavior | Description |
|---|---|---|---|---|
| `id` | Optional | `API value` | Available when supplied by the API | Object identifier supplied by the platform. |
| `unique_id` | Optional | `API value` | Available when supplied by the API | Stable identifier for the object. |
| `name` | Optional | `API value` | Available when supplied by the API | Name value supplied by the platform. |
| `mime_type` | Optional | `API value` | Available when supplied by the API | Platform-defined category for the associated mime. |
| `size` | Optional | `API value` | Available when supplied by the API | Size value supplied by the platform. |

### Soroush

**Source:** `bauson/soroush/models.py`.

| Field name | Required/Optional | Type | Default / behavior | Description |
|---|---|---|---|---|
| `*` | Dynamic | `API value` | Depends on the returned payload | This wrapper preserves platform response fields; the exact field names and values depend on the API response. |

## `EditedMessage`

**Supported:** Bale, Rubika

### Bale

**Source:** `bauson/bale/models.py`.

| Field name | Required/Optional | Type | Default / behavior | Description |
|---|---|---|---|---|
| `ok` | Optional | `API value` | Available when supplied by the API | Whether the API operation succeeded. |
| `message_id` | Optional | `API value` | Available when supplied by the API | Identifier of the message. |
| `date` | Optional | `API value` | Available when supplied by the API | Date or timestamp associated with the object. |
| `edit_date` | Optional | `API value` | Available when supplied by the API | Edit timestamp, when available. |
| `chat` | Derived | `Chat` | Computed or normalized from the payload | Chat object associated with the message. |
| `author` | Derived | `User` | Computed or normalized from the payload | User or sender object associated with the message. |
| `reply_markup` | Optional | `API value` | Available when supplied by the API | Keyboard or reply markup associated with the message. |
| `error_code` | Optional | `API value` | Available when supplied by the API | API error code, when returned. |
| `error_description` | Optional | `API value` | Available when supplied by the API | API error description, when returned. |

### Rubika

**Source:** `bauson/rubika/models.py`.

Bale-compatible response name for Rubika edit operation results.

| Field name | Required/Optional | Type | Default / behavior | Description |
|---|---|---|---|---|
| `message_id` | Derived | `API value` | Computed or normalized from the payload | Identifier of the message. |

## `Entities`

**Supported:** Bale, Soroush

### Bale

**Source:** `bauson/bale/models.py`.

| Field name | Required/Optional | Type | Default / behavior | Description |
|---|---|---|---|---|
| `entities` | Derived | `list[Entity]` | Computed or normalized from the payload | Text entities attached to the message. |

### Soroush

**Source:** `bauson/soroush/models.py`.

| Field name | Required/Optional | Type | Default / behavior | Description |
|---|---|---|---|---|
| `items` | Derived | `list[MessageEntity]` | Computed or normalized from the payload | Items included in the selection or collection. |

## `Entity`

**Supported:** Bale

### Bale

**Source:** `bauson/bale/models.py`.

| Field name | Required/Optional | Type | Default / behavior | Description |
|---|---|---|---|---|
| `type` | Optional | `API value` | Available when supplied by the API | Platform-defined type or category. |
| `offset` | Optional | `API value` | Available when supplied by the API | Offset value supplied by the platform. |
| `length` | Optional | `API value` | Available when supplied by the API | Length value supplied by the platform. |

## `Event`

**Supported:** Rubika

### Rubika

**Source:** `bauson/rubika/models.py`.

| Field name | Required/Optional | Type | Default / behavior | Description |
|---|---|---|---|---|
| `type` | Derived | `EventTypeEnum &#124; None` | `None` when the payload does not include the value | Platform-defined type or category. |
| `join_type` | Derived | `EventJoinTypeEnum &#124; None` | `None` when the payload does not include the value | Platform-defined category for the associated join. |
| `access_list` | Derived | `list[EnumChatAccess]` | Computed or normalized from the payload | List of chat access values. |

## `EventData`

**Supported:** Rubika

### Rubika

**Source:** `bauson/rubika/models.py`.

Bauson name for Rubika's event_data update payload.

| Field name | Required/Optional | Type | Default / behavior | Description |
|---|---|---|---|---|
| `type` | Derived | `EventTypeEnum &#124; None` | `None` when the payload does not include the value | Platform-defined type or category. |
| `join_type` | Derived | `EventJoinTypeEnum &#124; None` | `None` when the payload does not include the value | Platform-defined category for the associated join. |
| `access_list` | Derived | `list[EnumChatAccess]` | Computed or normalized from the payload | List of chat access values. |

## `File`

**Supported:** Bale, Rubika, Soroush

### Bale

**Source:** `bauson/bale/models.py`.

| Field name | Required/Optional | Type | Default / behavior | Description |
|---|---|---|---|---|
| `ok` | Optional | `API value` | Available when supplied by the API | Whether the API operation succeeded. |
| `id` | Optional | `API value` | Available when supplied by the API | Object identifier supplied by the platform. |
| `unique_id` | Optional | `API value` | Available when supplied by the API | Stable identifier for the object. |
| `size` | Optional | `API value` | Available when supplied by the API | Size value supplied by the platform. |
| `path` | Optional | `API value` | Available when supplied by the API | Path value supplied by the platform. |
| `error_code` | Optional | `API value` | Available when supplied by the API | API error code, when returned. |
| `error_description` | Optional | `API value` | Available when supplied by the API | API error description, when returned. |

### Rubika

**Source:** `bauson/rubika/models.py`.

File fields: file_id, file_name and size.

| Field name | Required/Optional | Type | Default / behavior | Description |
|---|---|---|---|---|
| `file_id` | Optional | `API value` | Read from the documented payload | Platform identifier used to refer to the file. |
| `file_name` | Optional | `API value` | Read from the documented payload | Name of the file. |
| `size` | Optional | `API value` | Read from the documented payload | Size value supplied by the platform. |

### Soroush

**Source:** `bauson/soroush/models.py`.

| Field name | Required/Optional | Type | Default / behavior | Description |
|---|---|---|---|---|
| `file_id` | Optional | `API value` | Available when supplied by the API | Platform identifier used to refer to the file. |
| `file_unique_id` | Optional | `API value` | Available when supplied by the API | Stable platform identifier for the file. |
| `file_size` | Optional | `API value` | Available when supplied by the API | File size in bytes, when supplied. |
| `file_path` | Optional | `API value` | Available when supplied by the API | Path or remote location of the file. |
| `id` | Optional | `API value` | Available when supplied by the API | Object identifier supplied by the platform. |
| `unique_id` | Optional | `API value` | Available when supplied by the API | Stable identifier for the object. |
| `size` | Optional | `API value` | Available when supplied by the API | Size value supplied by the platform. |
| `path` | Optional | `API value` | Available when supplied by the API | Path value supplied by the platform. |

## `FileInfo`

**Supported:** Rubika

### Rubika

**Source:** `bauson/rubika/models.py`.

| Field name | Required/Optional | Type | Default / behavior | Description |
|---|---|---|---|---|
| `file` | Derived | `File &#124; None` | `None` when the payload does not include the value | File value supplied by the platform. |
| `download_url` | Derived | `API value &#124; None` | `None` when the payload does not include the value | Download url value supplied by the platform. |

## `ForwardedFrom`

**Supported:** Rubika

### Rubika

**Source:** `bauson/rubika/models.py`.

Original-message information for forwarded messages.

| Field name | Required/Optional | Type | Default / behavior | Description |
|---|---|---|---|---|
| `type_from` | Derived | `ForwardedFromEnum &#124; None` | `None` when the payload does not include the value | Type from value supplied by the platform. |

## `ForwardOrigin`

**Supported:** Bale, Rubika

### Bale

**Source:** `bauson/bale/models.py`.

| Field name | Required/Optional | Type | Default / behavior | Description |
|---|---|---|---|---|
| `type` | Optional | `API value` | Available when supplied by the API | Platform-defined type or category. |
| `date` | Optional | `API value` | Available when supplied by the API | Date or timestamp associated with the object. |
| `sender_user` | Derived | `User` | Computed or normalized from the payload | Sender user value supplied by the platform. |

### Rubika

**Source:** `bauson/rubika/models.py`.

Bale-compatible name for Rubika's forwarded-from model.

| Field name | Required/Optional | Type | Default / behavior | Description |
|---|---|---|---|---|
| `type_from` | Derived | `ForwardedFromEnum &#124; None` | `None` when the payload does not include the value | Type from value supplied by the platform. |

## `GetMeResponse`

**Supported:** Bale, Rubika, Soroush

### Bale

**Source:** `bauson/bale/models.py`.

| Field name | Required/Optional | Type | Default / behavior | Description |
|---|---|---|---|---|
| `ok` | Optional | `API value` | Available when supplied by the API | Whether the API operation succeeded. |
| `id` | Optional | `API value` | Available when supplied by the API | Object identifier supplied by the platform. |
| `is_bot` | Optional | `API value` | Available when supplied by the API | Whether the user represents a bot. |
| `first_name` | Optional | `API value` | Available when supplied by the API | First name, when available. |
| `last_name` | Optional | `API value` | Available when supplied by the API | Last name, when available. |
| `full_name` | Optional | `API value` | Available when supplied by the API | Name composed from the first and last name. |
| `username` | Optional | `API value` | Available when supplied by the API | Username value, when available. |
| `has_main_web_app` | Optional | `API value` | Available when supplied by the API | Whether the object has main web app. |
| `has_topics_enabled` | Optional | `API value` | Available when supplied by the API | Whether the object has topics enabled. |
| `allows_users_to_create_topics` | Optional | `API value` | Available when supplied by the API | Allows users to create topics value supplied by the platform. |
| `can_join_groups` | Optional | `API value` | Available when supplied by the API | Whether the bot can be added to groups. |
| `error_code` | Optional | `API value` | Available when supplied by the API | API error code, when returned. |
| `error_description` | Optional | `API value` | Available when supplied by the API | API error description, when returned. |

### Rubika

**Source:** `bauson/rubika/models.py`.

| Field name | Required/Optional | Type | Default / behavior | Description |
|---|---|---|---|---|
| `bot` | Derived | `Bot &#124; None` | `None` when the payload does not include the value | Bot value supplied by the platform. |
| `ok` | Derived | `bool` | Computed or normalized from the payload | Whether the API operation succeeded. |

### Soroush

**Source:** `bauson/soroush/models.py`.

| Field name | Required/Optional | Type | Default / behavior | Description |
|---|---|---|---|---|
| `ok` | Optional | `API value` | Available when supplied by the API | Whether the API operation succeeded. |
| `result` | Derived | `User` | Computed or normalized from the payload | API result payload. |
| `username` | Optional | `API value` | Available when supplied by the API | Username value, when available. |
| `first_name` | Optional | `API value` | Available when supplied by the API | First name, when available. |
| `id` | Optional | `API value` | Available when supplied by the API | Object identifier supplied by the platform. |
| `can_join_groups` | Optional | `API value` | Available when supplied by the API | Whether the bot can be added to groups. |
| `can_read_all_group_messages` | Optional | `API value` | Available when supplied by the API | Whether the bot can read all group messages. |
| `supports_inline_queries` | Optional | `API value` | Available when supplied by the API | Whether inline queries are supported. |
| `error_code` | Optional | `API value` | Available when supplied by the API | API error code, when returned. |
| `error_description` | Optional | `API value` | Available when supplied by the API | API error description, when returned. |

## `InlineMessage`

**Supported:** Rubika

### Rubika

**Source:** `bauson/rubika/models.py`.

| Field name | Required/Optional | Type | Default / behavior | Description |
|---|---|---|---|---|
| `sender_id` | Optional | `API value` | Available when supplied by the API | Identifier of the user who sent the message. |
| `user_id` | Optional | `API value` | Available when supplied by the API | Identifier of the user associated with the object. |
| `file` | Derived | `File &#124; None` | `None` when the payload does not include the value | File value supplied by the platform. |
| `location` | Derived | `Location &#124; None` | `None` when the payload does not include the value | Location data associated with the object. |
| `aux_data` | Derived | `AuxData &#124; None` | `None` when the payload does not include the value | Auxiliary data supplied with a message. |
| `message_text_update` | Derived | `MessageTextUpdate &#124; None` | `None` when the payload does not include the value | Message text update value supplied by the platform. |
| `message_keypad_update` | Derived | `MessageKeypadUpdate &#124; None` | `None` when the payload does not include the value | Message keypad update value supplied by the platform. |
| `button_id` | Derived | `API value &#124; None` | `None` when the payload does not include the value | Identifier for the associated button. |
| `chat_id` | Derived | `API value` | Computed or normalized from the payload | Identifier of the chat associated with the object. |
| `message_id` | Derived | `API value` | Computed or normalized from the payload | Identifier of the message. |

## `InlineQuery`

**Supported:** Rubika

### Rubika

**Source:** `bauson/rubika/models.py`.

Raw documented ReceiveQuery payload with dynamic field access. Rubika's reference lists the endpoint but does not fully specify its body; unknown fields are deliberately retained instead of being guessed.

| Field name | Required/Optional | Type | Default / behavior | Description |
|---|---|---|---|---|
| `*` | Dynamic | `API value` | Depends on the returned payload | This wrapper preserves platform response fields; the exact field names and values depend on the API response. |

## `InputMedia`

**Supported:** Soroush

### Soroush

**Source:** `bauson/soroush/models.py`.

| Field name | Required/Optional | Type | Default / behavior | Description |
|---|---|---|---|---|
| `*` | Dynamic | `API value` | Depends on the returned payload | This wrapper preserves platform response fields; the exact field names and values depend on the API response. |

## `InputMediaAnimation`

**Supported:** Soroush

### Soroush

**Source:** `bauson/soroush/models.py`.

| Field name | Required/Optional | Type | Default / behavior | Description |
|---|---|---|---|---|
| `*` | Dynamic | `API value` | Depends on the returned payload | This wrapper preserves platform response fields; the exact field names and values depend on the API response. |

## `InputMediaAudio`

**Supported:** Soroush

### Soroush

**Source:** `bauson/soroush/models.py`.

| Field name | Required/Optional | Type | Default / behavior | Description |
|---|---|---|---|---|
| `*` | Dynamic | `API value` | Depends on the returned payload | This wrapper preserves platform response fields; the exact field names and values depend on the API response. |

## `InputMediaDocument`

**Supported:** Soroush

### Soroush

**Source:** `bauson/soroush/models.py`.

| Field name | Required/Optional | Type | Default / behavior | Description |
|---|---|---|---|---|
| `*` | Dynamic | `API value` | Depends on the returned payload | This wrapper preserves platform response fields; the exact field names and values depend on the API response. |

## `InputMediaLivePhoto`

**Supported:** Soroush

### Soroush

**Source:** `bauson/soroush/models.py`.

| Field name | Required/Optional | Type | Default / behavior | Description |
|---|---|---|---|---|
| `*` | Dynamic | `API value` | Depends on the returned payload | This wrapper preserves platform response fields; the exact field names and values depend on the API response. |

## `InputMediaPhoto`

**Supported:** Bale, Soroush

### Bale

**Source:** `bauson/bale/models.py`.

| Field name | Required/Optional | Type | Default / behavior | Description |
|---|---|---|---|---|
| `media` | Optional | `API value` | Available when supplied by the API | Media value supplied by the platform. |
| `caption` | Optional | `API value` | Available when supplied by the API | Caption associated with a media message. |
| `is_local_file` | Optional | `API value` | Available when supplied by the API | Whether the object is local file. |
| `file_name` | Derived | `API value &#124; None` | `None` when the payload does not include the value | Name of the file. |

### Soroush

**Source:** `bauson/soroush/models.py`.

| Field name | Required/Optional | Type | Default / behavior | Description |
|---|---|---|---|---|
| `*` | Dynamic | `API value` | Depends on the returned payload | This wrapper preserves platform response fields; the exact field names and values depend on the API response. |

## `InputMediaVideo`

**Supported:** Soroush

### Soroush

**Source:** `bauson/soroush/models.py`.

| Field name | Required/Optional | Type | Default / behavior | Description |
|---|---|---|---|---|
| `*` | Dynamic | `API value` | Depends on the returned payload | This wrapper preserves platform response fields; the exact field names and values depend on the API response. |

## `InputSticker`

**Supported:** Bale

### Bale

**Source:** `bauson/bale/models.py`.

| Field name | Required/Optional | Type | Default / behavior | Description |
|---|---|---|---|---|
| `sticker` | Optional | `API value` | Available when supplied by the API | Sticker information associated with the message or object. |
| `format` | Optional | `API value` | Available when supplied by the API | Format value supplied by the platform. |
| `emoji_list` | Optional | `API value` | Available when supplied by the API | Emoji list value supplied by the platform. |
| `mask_position` | Optional | `API value` | Available when supplied by the API | Mask position value supplied by the platform. |
| `keywords` | Optional | `API value` | Available when supplied by the API | Keywords value supplied by the platform. |

## `Invoice`

**Supported:** Bale

### Bale

**Source:** `bauson/bale/models.py`.

| Field name | Required/Optional | Type | Default / behavior | Description |
|---|---|---|---|---|
| `title` | Optional | `API value` | Available when supplied by the API | Title text. |
| `description` | Optional | `API value` | Available when supplied by the API | Description text. |
| `start_parameter` | Optional | `API value` | Available when supplied by the API | Start parameter value supplied by the platform. |
| `currency` | Optional | `API value` | Available when supplied by the API | Currency value supplied by the platform. |
| `total_amount` | Optional | `API value` | Available when supplied by the API | Total amount value supplied by the platform. |

## `KeyboardButton`

**Supported:** Rubika

### Rubika

**Source:** `bauson/rubika/models.py`.

| Field name | Required/Optional | Type | Default / behavior | Description |
|---|---|---|---|---|
| `type` | Derived | `ButtonTypeEnum &#124; None` | `None` when the payload does not include the value | Platform-defined type or category. |

## `Keypad`

**Supported:** Rubika

### Rubika

**Source:** `bauson/rubika/models.py`.

| Field name | Required/Optional | Type | Default / behavior | Description |
|---|---|---|---|---|
| `rows` | Derived | `list[KeypadRow]` | Computed or normalized from the payload | Rows included in the keyboard. |

## `KeypadRow`

**Supported:** Rubika

### Rubika

**Source:** `bauson/rubika/models.py`.

| Field name | Required/Optional | Type | Default / behavior | Description |
|---|---|---|---|---|
| `buttons` | Derived | `list[KeyboardButton]` | Computed or normalized from the payload | Buttons included in the keyboard row. |

## `LabeledPrice`

**Supported:** Bale

### Bale

**Source:** `bauson/bale/models.py`.

| Field name | Required/Optional | Type | Default / behavior | Description |
|---|---|---|---|---|
| `label` | Optional | `API value` | Available when supplied by the API | Label value supplied by the platform. |
| `amount` | Optional | `API value` | Available when supplied by the API | Amount value supplied by the platform. |

## `LiveLocation`

**Supported:** Rubika

### Rubika

**Source:** `bauson/rubika/models.py`.

| Field name | Required/Optional | Type | Default / behavior | Description |
|---|---|---|---|---|
| `current_location` | Derived | `Location &#124; None` | `None` when the payload does not include the value | Current location value supplied by the platform. |
| `status` | Derived | `LiveLocationStatusEnum &#124; None` | `None` when the payload does not include the value | Platform-defined status value. |

## `Location`

**Supported:** Bale, Rubika, Soroush

### Bale

**Source:** `bauson/bale/models.py`.

| Field name | Required/Optional | Type | Default / behavior | Description |
|---|---|---|---|---|
| `longitude` | Optional | `API value` | Available when supplied by the API | Longitude coordinate. |
| `latitude` | Optional | `API value` | Available when supplied by the API | Latitude coordinate. |

### Rubika

**Source:** `bauson/rubika/models.py`.

| Field name | Required/Optional | Type | Default / behavior | Description |
|---|---|---|---|---|
| `*` | Dynamic | `API value` | Depends on the returned payload | This wrapper preserves platform response fields; the exact field names and values depend on the API response. |

### Soroush

**Source:** `bauson/soroush/models.py`.

| Field name | Required/Optional | Type | Default / behavior | Description |
|---|---|---|---|---|
| `*` | Dynamic | `API value` | Depends on the returned payload | This wrapper preserves platform response fields; the exact field names and values depend on the API response. |

## `MaskPosition`

**Supported:** Soroush

### Soroush

**Source:** `bauson/soroush/models.py`.

| Field name | Required/Optional | Type | Default / behavior | Description |
|---|---|---|---|---|
| `*` | Dynamic | `API value` | Depends on the returned payload | This wrapper preserves platform response fields; the exact field names and values depend on the API response. |

## `Media`

**Supported:** Bale

### Bale

**Source:** `bauson/bale/models.py`.

| Field name | Required/Optional | Type | Default / behavior | Description |
|---|---|---|---|---|
| `id` | Optional | `API value` | Available when supplied by the API | Object identifier supplied by the platform. |
| `unique_id` | Optional | `API value` | Available when supplied by the API | Stable identifier for the object. |
| `width` | Optional | `API value` | Available when supplied by the API | Media or image width. |
| `height` | Optional | `API value` | Available when supplied by the API | Media or image height. |
| `duration` | Optional | `API value` | Available when supplied by the API | Media duration, when supplied. |
| `mime_type` | Optional | `API value` | Available when supplied by the API | Platform-defined category for the associated mime. |
| `size` | Optional | `API value` | Available when supplied by the API | Size value supplied by the platform. |
| `thumb` | Derived | `Thumb` | Computed or normalized from the payload | Thumb value supplied by the platform. |

## `Message`

**Supported:** Rubika, Soroush

### Rubika

**Source:** `bauson/rubika/models.py`.

Rubika message model with Bale-style convenience properties.

| Field name | Required/Optional | Type | Default / behavior | Description |
|---|---|---|---|---|
| `metadata` | Derived | `Metadata &#124; None` | `None` when the payload does not include the value | Platform-specific metadata attached to the object. |
| `sender_type` | Derived | `MessageSenderEnum &#124; None` | `None` when the payload does not include the value | Platform-defined category for the associated sender. |
| `author` | Derived | `User &#124; None` | `None` when the payload does not include the value | User or sender object associated with the message. |
| `chat` | Derived | `Chat` | Computed or normalized from the payload | Chat object associated with the message. |
| `caption` | Derived | `API value &#124; None` | `None` when the payload does not include the value | Caption associated with a media message. |
| `chat_id` | Derived | `API value` | Computed or normalized from the payload | Identifier of the chat associated with the object. |
| `user_id` | Derived | `API value` | Computed or normalized from the payload | Identifier of the user associated with the object. |
| `chat_type` | Derived | `API value` | Computed or normalized from the payload | Platform-defined chat type. |
| `message_id` | Derived | `API value` | Computed or normalized from the payload | Identifier of the message. |
| `reply_to_message` | Derived | `API value` | Computed or normalized from the payload | Original message being replied to, when present. |

### Soroush

**Source:** `bauson/soroush/models.py`.

| Field name | Required/Optional | Type | Default / behavior | Description |
|---|---|---|---|---|
| `message_id` | Optional | `API value` | Available when supplied by the API | Identifier of the message. |
| `date` | Optional | `API value` | Available when supplied by the API | Date or timestamp associated with the object. |
| `chat` | Derived | `Chat` | Computed or normalized from the payload | Chat object associated with the message. |
| `author` | Derived | `User` | Computed or normalized from the payload | User or sender object associated with the message. |
| `from_user` | Derived | `User` | Computed or normalized from the payload | User object representing the sender. |
| `text` | Optional | `API value` | Available when supplied by the API | Text content associated with the message or update. |
| `entities` | Derived | `Entities &#124; None` | `None` when the payload does not include the value | Text entities attached to the message. |
| `animation` | Derived | `Animation &#124; None` | `None` when the payload does not include the value | Animation information associated with the message or object. |
| `audio` | Derived | `Audio &#124; None` | `None` when the payload does not include the value | Audio information associated with the message or object. |
| `document` | Derived | `Document &#124; None` | `None` when the payload does not include the value | Document information associated with the message or object. |
| `photo` | Derived | `Photo &#124; None` | `None` when the payload does not include the value | Photo information associated with the message or object. |
| `sticker` | Derived | `Sticker &#124; None` | `None` when the payload does not include the value | Sticker information associated with the message or object. |
| `video` | Derived | `Video &#124; None` | `None` when the payload does not include the value | Video information associated with the message or object. |
| `video_note` | Derived | `VideoNote &#124; None` | `None` when the payload does not include the value | Video note value supplied by the platform. |
| `voice` | Derived | `Voice &#124; None` | `None` when the payload does not include the value | Voice-message information associated with the message or object. |
| `caption` | Optional | `API value` | Available when supplied by the API | Caption associated with a media message. |
| `caption_entities` | Derived | `Entities &#124; None` | `None` when the payload does not include the value | Entities attached to a media caption. |
| `contact` | Derived | `Contact &#124; None` | `None` when the payload does not include the value | Contact data associated with the object. |
| `location` | Derived | `Location &#124; None` | `None` when the payload does not include the value | Location data associated with the object. |
| `reply_to_message` | Derived | `Message &#124; None` | `None` when the payload does not include the value | Original message being replied to, when present. |
| `forward_date` | Optional | `API value` | Available when supplied by the API | Date or timestamp of the forwarded message. |
| `forward_from` | Derived | `User &#124; None` | `None` when the payload does not include the value | Original sender of the forwarded message. |
| `forward_from_chat` | Derived | `Chat &#124; None` | `None` when the payload does not include the value | Original chat of the forwarded message. |
| `forward_from_message_id` | Optional | `API value` | Available when supplied by the API | Original message identifier in a forwarded message. |
| `forward_sender_name` | Optional | `API value` | Available when supplied by the API | Display name of the sender in a forwarded message. |
| `forward_signature` | Optional | `API value` | Available when supplied by the API | Signature associated with a forwarded message. |
| `via_bot` | Derived | `User &#124; None` | `None` when the payload does not include the value | Bot through which the message was sent. |
| `media_group_id` | Optional | `API value` | Available when supplied by the API | Identifier shared by messages in a media group. |
| `edit_date` | Optional | `API value` | Available when supplied by the API | Edit timestamp, when available. |
| `has_protected_content` | Optional | `API value` | Available when supplied by the API | Whether the object has protected content. |
| `new_chat_title` | Optional | `API value` | Available when supplied by the API | New chat title value supplied by the platform. |
| `new_chat_photo` | Derived | `Photo &#124; None` | `None` when the payload does not include the value | New chat photo value supplied by the platform. |
| `pinned_message` | Derived | `Message &#124; None` | `None` when the payload does not include the value | Pinned message associated with the chat. |
| `reply_markup` | Optional | `API value` | Available when supplied by the API | Keyboard or reply markup associated with the message. |

## `MessageEntity`

**Supported:** Soroush

### Soroush

**Source:** `bauson/soroush/models.py`.

| Field name | Required/Optional | Type | Default / behavior | Description |
|---|---|---|---|---|
| `user` | Derived | `User &#124; None` | `None` when the payload does not include the value | User value supplied by the platform. |

## `MessageId`

**Supported:** Rubika, Soroush

### Rubika

**Source:** `bauson/rubika/models.py`.

| Field name | Required/Optional | Type | Default / behavior | Description |
|---|---|---|---|---|
| `message_id` | Derived | `API value` | Computed or normalized from the payload | Identifier of the message. |

### Soroush

**Source:** `bauson/soroush/models.py`.

| Field name | Required/Optional | Type | Default / behavior | Description |
|---|---|---|---|---|
| `ok` | Derived | `API value &#124; None` | `None` when the payload does not include the value | Whether the API operation succeeded. |
| `result` | Optional | `API value` | Available when supplied by the API | API result payload. |
| `message_id` | Derived | `API value &#124; None` | `None` when the payload does not include the value | Identifier of the message. |
| `error_code` | Derived | `API value &#124; None` | `None` when the payload does not include the value | API error code, when returned. |
| `error_description` | Derived | `API value &#124; None` | `None` when the payload does not include the value | API error description, when returned. |

## `MessageKeypadUpdate`

**Supported:** Rubika

### Rubika

**Source:** `bauson/rubika/models.py`.

| Field name | Required/Optional | Type | Default / behavior | Description |
|---|---|---|---|---|
| `inline_keypad` | Derived | `Keypad &#124; None` | `None` when the payload does not include the value | Inline keypad attached to a message update. |

## `MessageResponse`

**Supported:** Bale, Rubika, Soroush

### Bale

**Source:** `bauson/bale/models.py`.

| Field name | Required/Optional | Type | Default / behavior | Description |
|---|---|---|---|---|
| `ok` | Optional | `API value` | Available when supplied by the API | Whether the API operation succeeded. |
| `message_id` | Optional | `API value` | Available when supplied by the API | Identifier of the message. |
| `author` | Derived | `User` | Computed or normalized from the payload | User or sender object associated with the message. |
| `date` | Optional | `API value` | Available when supplied by the API | Date or timestamp associated with the object. |
| `chat` | Derived | `Chat` | Computed or normalized from the payload | Chat object associated with the message. |
| `text` | Optional | `API value` | Available when supplied by the API | Text content associated with the message or update. |
| `forward_date` | Optional | `API value` | Available when supplied by the API | Date or timestamp of the forwarded message. |
| `invoice` | Derived | `Invoice &#124; None` | `None` when the payload does not include the value | Invoice value supplied by the platform. |
| `photo` | Derived | `Photo &#124; None` | `None` when the payload does not include the value | Photo information associated with the message or object. |
| `document` | Derived | `Document &#124; None` | `None` when the payload does not include the value | Document information associated with the message or object. |
| `audio` | Derived | `Audio &#124; None` | `None` when the payload does not include the value | Audio information associated with the message or object. |
| `voice` | Derived | `Voice &#124; None` | `None` when the payload does not include the value | Voice-message information associated with the message or object. |
| `video` | Derived | `Media &#124; None` | `None` when the payload does not include the value | Video information associated with the message or object. |
| `animation` | Derived | `Media &#124; None` | `None` when the payload does not include the value | Animation information associated with the message or object. |
| `sticker` | Derived | `Sticker &#124; None` | `None` when the payload does not include the value | Sticker information associated with the message or object. |
| `location` | Derived | `Location &#124; None` | `None` when the payload does not include the value | Location data associated with the object. |
| `contact` | Derived | `Contact &#124; None` | `None` when the payload does not include the value | Contact data associated with the object. |
| `entities` | Derived | `Entities &#124; None` | `None` when the payload does not include the value | Text entities attached to the message. |
| `caption` | Optional | `API value` | Available when supplied by the API | Caption associated with a media message. |
| `successful_payment` | Derived | `SuccessfulPayment &#124; None` | `None` when the payload does not include the value | Successful payment value supplied by the platform. |
| `message_thread_id` | Optional | `API value` | Available when supplied by the API | Identifier of the message thread or topic. |
| `error_code` | Optional | `API value` | Available when supplied by the API | API error code, when returned. |
| `error_description` | Optional | `API value` | Available when supplied by the API | API error description, when returned. |

### Rubika

**Source:** `bauson/rubika/models.py`.

Bale-compatible response name for Rubika's message_id result.

| Field name | Required/Optional | Type | Default / behavior | Description |
|---|---|---|---|---|
| `message_id` | Derived | `API value` | Computed or normalized from the payload | Identifier of the message. |

### Soroush

**Source:** `bauson/soroush/models.py`.

| Field name | Required/Optional | Type | Default / behavior | Description |
|---|---|---|---|---|
| `ok` | Optional | `API value` | Available when supplied by the API | Whether the API operation succeeded. |
| `result` | Derived | `Message &#124; API value` | Computed or normalized from the payload | API result payload. |
| `message_id` | Derived | `API value &#124; None` | `None` when the payload does not include the value | Identifier of the message. |
| `author` | Derived | `User` | Computed or normalized from the payload | User or sender object associated with the message. |
| `from_user` | Optional | `API value` | Available when supplied by the API | User object representing the sender. |
| `date` | Derived | `API value &#124; None` | `None` when the payload does not include the value | Date or timestamp associated with the object. |
| `chat` | Derived | `Chat` | Computed or normalized from the payload | Chat object associated with the message. |
| `text` | Derived | `API value &#124; None` | `None` when the payload does not include the value | Text content associated with the message or update. |
| `caption` | Derived | `API value &#124; None` | `None` when the payload does not include the value | Caption associated with a media message. |
| `photo` | Derived | `Photo &#124; None` | `None` when the payload does not include the value | Photo information associated with the message or object. |
| `document` | Optional | `API value` | Available when supplied by the API | Document information associated with the message or object. |
| `audio` | Optional | `API value` | Available when supplied by the API | Audio information associated with the message or object. |
| `voice` | Optional | `API value` | Available when supplied by the API | Voice-message information associated with the message or object. |
| `video` | Optional | `API value` | Available when supplied by the API | Video information associated with the message or object. |
| `video_note` | Optional | `API value` | Available when supplied by the API | Video note value supplied by the platform. |
| `animation` | Optional | `API value` | Available when supplied by the API | Animation information associated with the message or object. |
| `sticker` | Optional | `API value` | Available when supplied by the API | Sticker information associated with the message or object. |
| `location` | Optional | `API value` | Available when supplied by the API | Location data associated with the object. |
| `contact` | Optional | `API value` | Available when supplied by the API | Contact data associated with the object. |
| `entities` | Derived | `Entities &#124; None` | `None` when the payload does not include the value | Text entities attached to the message. |
| `caption_entities` | Derived | `Entities &#124; None` | `None` when the payload does not include the value | Entities attached to a media caption. |
| `media_group_id` | Derived | `API value &#124; None` | `None` when the payload does not include the value | Identifier shared by messages in a media group. |
| `error_code` | Optional | `API value` | Available when supplied by the API | API error code, when returned. |
| `error_description` | Optional | `API value` | Available when supplied by the API | API error description, when returned. |

## `MessageTextUpdate`

**Supported:** Rubika

### Rubika

**Source:** `bauson/rubika/models.py`.

Text replacement data associated with an InlineKeypad interaction.

| Field name | Required/Optional | Type | Default / behavior | Description |
|---|---|---|---|---|
| `*` | Dynamic | `API value` | Depends on the returned payload | This wrapper preserves platform response fields; the exact field names and values depend on the API response. |

## `Metadata`

**Supported:** Rubika

### Rubika

**Source:** `bauson/rubika/models.py`.

| Field name | Required/Optional | Type | Default / behavior | Description |
|---|---|---|---|---|
| `meta_data_parts` | Derived | `list[MetadataPart]` | Computed or normalized from the payload | List of metadata parts. |

## `MetadataPart`

**Supported:** Rubika

### Rubika

**Source:** `bauson/rubika/models.py`.

| Field name | Required/Optional | Type | Default / behavior | Description |
|---|---|---|---|---|
| `type` | Derived | `MetadataTypeEnum &#124; None` | `None` when the payload does not include the value | Platform-defined type or category. |

## `PaymentStatus`

**Supported:** Rubika

### Rubika

**Source:** `bauson/rubika/models.py`.

| Field name | Required/Optional | Type | Default / behavior | Description |
|---|---|---|---|---|
| `status` | Derived | `PaymentStatusEnum &#124; None` | `None` when the payload does not include the value | Platform-defined status value. |

## `Photo`

**Supported:** Bale, Soroush

### Bale

**Source:** `bauson/bale/models.py`.

| Field name | Required/Optional | Type | Default / behavior | Description |
|---|---|---|---|---|
| `photos` | Derived | `list[PhotoSize]` | Computed or normalized from the payload | Collection of photo sizes. |

### Soroush

**Source:** `bauson/soroush/models.py`.

| Field name | Required/Optional | Type | Default / behavior | Description |
|---|---|---|---|---|
| `photos` | Derived | `list[PhotoSize]` | Computed or normalized from the payload | Collection of photo sizes. |

## `PhotoSize`

**Supported:** Bale, Soroush

### Bale

**Source:** `bauson/bale/models.py`.

| Field name | Required/Optional | Type | Default / behavior | Description |
|---|---|---|---|---|
| `id` | Optional | `API value` | Available when supplied by the API | Object identifier supplied by the platform. |
| `unique_id` | Optional | `API value` | Available when supplied by the API | Stable identifier for the object. |
| `width` | Optional | `API value` | Available when supplied by the API | Media or image width. |
| `height` | Optional | `API value` | Available when supplied by the API | Media or image height. |
| `size` | Optional | `API value` | Available when supplied by the API | Size value supplied by the platform. |

### Soroush

**Source:** `bauson/soroush/models.py`.

| Field name | Required/Optional | Type | Default / behavior | Description |
|---|---|---|---|---|
| `id` | Optional | `API value` | Available when supplied by the API | Object identifier supplied by the platform. |
| `unique_id` | Optional | `API value` | Available when supplied by the API | Stable identifier for the object. |
| `file_id` | Optional | `API value` | Available when supplied by the API | Platform identifier used to refer to the file. |
| `file_unique_id` | Optional | `API value` | Available when supplied by the API | Stable platform identifier for the file. |
| `width` | Optional | `API value` | Available when supplied by the API | Media or image width. |
| `height` | Optional | `API value` | Available when supplied by the API | Media or image height. |
| `size` | Optional | `API value` | Available when supplied by the API | Size value supplied by the platform. |
| `file_size` | Optional | `API value` | Available when supplied by the API | File size in bytes, when supplied. |

## `Poll`

**Supported:** Rubika

### Rubika

**Source:** `bauson/rubika/models.py`.

| Field name | Required/Optional | Type | Default / behavior | Description |
|---|---|---|---|---|
| `poll_status` | Derived | `PollStatus &#124; None` | `None` when the payload does not include the value | Poll status value supplied by the platform. |

## `PollStatus`

**Supported:** Rubika

### Rubika

**Source:** `bauson/rubika/models.py`.

| Field name | Required/Optional | Type | Default / behavior | Description |
|---|---|---|---|---|
| `state` | Derived | `PollStatusEnum &#124; None` | `None` when the payload does not include the value | State value supplied by the platform. |

## `PreCheckoutQuery`

**Supported:** Bale

### Bale

**Source:** `bauson/bale/models.py`.

| Field name | Required/Optional | Type | Default / behavior | Description |
|---|---|---|---|---|
| `id` | Optional | `API value` | Available when supplied by the API | Object identifier supplied by the platform. |
| `currency` | Optional | `API value` | Available when supplied by the API | Currency value supplied by the platform. |
| `total_amount` | Optional | `API value` | Available when supplied by the API | Total amount value supplied by the platform. |
| `invoice_payload` | Optional | `API value` | Available when supplied by the API | Invoice payload value supplied by the platform. |
| `author` | Derived | `User` | Computed or normalized from the payload | User or sender object associated with the message. |
| `from_user` | Optional | `API value` | Available when supplied by the API | User object representing the sender. |

## `ReplyMessage`

**Supported:** Bale, Rubika

### Bale

**Source:** `bauson/bale/models.py`.

| Field name | Required/Optional | Type | Default / behavior | Description |
|---|---|---|---|---|
| `message_id` | Optional | `API value` | Available when supplied by the API | Identifier of the message. |
| `date` | Optional | `API value` | Available when supplied by the API | Date or timestamp associated with the object. |
| `text` | Optional | `API value` | Available when supplied by the API | Text content associated with the message or update. |
| `audio` | Derived | `Audio &#124; None` | `None` when the payload does not include the value | Audio information associated with the message or object. |
| `document` | Derived | `Document &#124; None` | `None` when the payload does not include the value | Document information associated with the message or object. |
| `caption` | Optional | `API value` | Available when supplied by the API | Caption associated with a media message. |
| `author` | Derived | `User` | Computed or normalized from the payload | User or sender object associated with the message. |
| `chat` | Derived | `Chat` | Computed or normalized from the payload | Chat object associated with the message. |
| `photo` | Derived | `Photo &#124; None` | `None` when the payload does not include the value | Photo information associated with the message or object. |
| `voice` | Derived | `Voice &#124; None` | `None` when the payload does not include the value | Voice-message information associated with the message or object. |
| `video` | Derived | `Media &#124; None` | `None` when the payload does not include the value | Video information associated with the message or object. |
| `sticker` | Derived | `Sticker &#124; None` | `None` when the payload does not include the value | Sticker information associated with the message or object. |
| `animation` | Derived | `Media &#124; None` | `None` when the payload does not include the value | Animation information associated with the message or object. |
| `successful_payment` | Derived | `SuccessfulPayment &#124; None` | `None` when the payload does not include the value | Successful payment value supplied by the platform. |
| `message_thread_id` | Optional | `API value` | Available when supplied by the API | Identifier of the message thread or topic. |
| `web_app_data` | Derived | `WebAppData &#124; None` | `None` when the payload does not include the value | Web app data value supplied by the platform. |
| `location` | Derived | `Location &#124; None` | `None` when the payload does not include the value | Location data associated with the object. |
| `contact` | Derived | `Contact &#124; None` | `None` when the payload does not include the value | Contact data associated with the object. |
| `entities` | Derived | `Entities &#124; None` | `None` when the payload does not include the value | Text entities attached to the message. |

### Rubika

**Source:** `bauson/rubika/models.py`.

Bale-compatible name for a message used as a reply target.

| Field name | Required/Optional | Type | Default / behavior | Description |
|---|---|---|---|---|
| `metadata` | Derived | `Metadata &#124; None` | `None` when the payload does not include the value | Platform-specific metadata attached to the object. |
| `sender_type` | Derived | `MessageSenderEnum &#124; None` | `None` when the payload does not include the value | Platform-defined category for the associated sender. |
| `author` | Derived | `User &#124; None` | `None` when the payload does not include the value | User or sender object associated with the message. |
| `chat` | Derived | `Chat` | Computed or normalized from the payload | Chat object associated with the message. |
| `caption` | Derived | `API value &#124; None` | `None` when the payload does not include the value | Caption associated with a media message. |
| `chat_id` | Derived | `API value` | Computed or normalized from the payload | Identifier of the chat associated with the object. |
| `user_id` | Derived | `API value` | Computed or normalized from the payload | Identifier of the user associated with the object. |
| `chat_type` | Derived | `API value` | Computed or normalized from the payload | Platform-defined chat type. |
| `message_id` | Derived | `API value` | Computed or normalized from the payload | Identifier of the message. |
| `reply_to_message` | Derived | `API value` | Computed or normalized from the payload | Original message being replied to, when present. |

## `ResponseParameters`

**Supported:** Soroush

### Soroush

**Source:** `bauson/soroush/models.py`.

| Field name | Required/Optional | Type | Default / behavior | Description |
|---|---|---|---|---|
| `*` | Dynamic | `API value` | Depends on the returned payload | This wrapper preserves platform response fields; the exact field names and values depend on the API response. |

## `SendMediaGroupResult`

**Supported:** Bale, Soroush

### Bale

**Source:** `bauson/bale/models.py`.

| Field name | Required/Optional | Type | Default / behavior | Description |
|---|---|---|---|---|
| `ok` | Optional | `API value` | Available when supplied by the API | Whether the API operation succeeded. |
| `messages` | Derived | `list[SendMediaResult]` | Computed or normalized from the payload | Collection of message results. |
| `error_code` | Optional | `API value` | Available when supplied by the API | API error code, when returned. |
| `error_description` | Optional | `API value` | Available when supplied by the API | API error description, when returned. |

### Soroush

**Source:** `bauson/soroush/models.py`.

| Field name | Required/Optional | Type | Default / behavior | Description |
|---|---|---|---|---|
| `ok` | Optional | `API value` | Available when supplied by the API | Whether the API operation succeeded. |
| `messages` | Derived | `list[MessageResponse]` | Computed or normalized from the payload | Collection of message results. |
| `error_code` | Optional | `API value` | Available when supplied by the API | API error code, when returned. |
| `error_description` | Optional | `API value` | Available when supplied by the API | API error description, when returned. |

## `SendMediaResult`

**Supported:** Bale, Rubika, Soroush

### Bale

**Source:** `bauson/bale/models.py`.

| Field name | Required/Optional | Type | Default / behavior | Description |
|---|---|---|---|---|
| `ok` | Optional | `API value` | Available when supplied by the API | Whether the API operation succeeded. |
| `message_id` | Optional | `API value` | Available when supplied by the API | Identifier of the message. |
| `author` | Derived | `User` | Computed or normalized from the payload | User or sender object associated with the message. |
| `date` | Optional | `API value` | Available when supplied by the API | Date or timestamp associated with the object. |
| `chat` | Derived | `Chat` | Computed or normalized from the payload | Chat object associated with the message. |
| `photo` | Derived | `Photo` | Computed or normalized from the payload | Photo information associated with the message or object. |
| `document` | Derived | `Document` | Computed or normalized from the payload | Document information associated with the message or object. |
| `audio` | Derived | `Audio` | Computed or normalized from the payload | Audio information associated with the message or object. |
| `video` | Derived | `Media` | Computed or normalized from the payload | Video information associated with the message or object. |
| `animation` | Derived | `Media` | Computed or normalized from the payload | Animation information associated with the message or object. |
| `voice` | Derived | `Voice` | Computed or normalized from the payload | Voice-message information associated with the message or object. |
| `sticker` | Derived | `Sticker` | Computed or normalized from the payload | Sticker information associated with the message or object. |
| `media_group_id` | Optional | `API value` | Available when supplied by the API | Identifier shared by messages in a media group. |
| `error_code` | Optional | `API value` | Available when supplied by the API | API error code, when returned. |
| `error_description` | Optional | `API value` | Available when supplied by the API | API error description, when returned. |

### Rubika

**Source:** `bauson/rubika/models.py`.

Bale-compatible response name for Rubika sendFile results.

| Field name | Required/Optional | Type | Default / behavior | Description |
|---|---|---|---|---|
| `message_id` | Derived | `API value` | Computed or normalized from the payload | Identifier of the message. |

### Soroush

**Source:** `bauson/soroush/models.py`.

| Field name | Required/Optional | Type | Default / behavior | Description |
|---|---|---|---|---|
| `ok` | Optional | `API value` | Available when supplied by the API | Whether the API operation succeeded. |
| `result` | Derived | `Message &#124; API value` | Computed or normalized from the payload | API result payload. |
| `message_id` | Derived | `API value &#124; None` | `None` when the payload does not include the value | Identifier of the message. |
| `author` | Derived | `User` | Computed or normalized from the payload | User or sender object associated with the message. |
| `from_user` | Optional | `API value` | Available when supplied by the API | User object representing the sender. |
| `date` | Derived | `API value &#124; None` | `None` when the payload does not include the value | Date or timestamp associated with the object. |
| `chat` | Derived | `Chat` | Computed or normalized from the payload | Chat object associated with the message. |
| `text` | Derived | `API value &#124; None` | `None` when the payload does not include the value | Text content associated with the message or update. |
| `caption` | Derived | `API value &#124; None` | `None` when the payload does not include the value | Caption associated with a media message. |
| `photo` | Derived | `Photo &#124; None` | `None` when the payload does not include the value | Photo information associated with the message or object. |
| `document` | Optional | `API value` | Available when supplied by the API | Document information associated with the message or object. |
| `audio` | Optional | `API value` | Available when supplied by the API | Audio information associated with the message or object. |
| `voice` | Optional | `API value` | Available when supplied by the API | Voice-message information associated with the message or object. |
| `video` | Optional | `API value` | Available when supplied by the API | Video information associated with the message or object. |
| `video_note` | Optional | `API value` | Available when supplied by the API | Video note value supplied by the platform. |
| `animation` | Optional | `API value` | Available when supplied by the API | Animation information associated with the message or object. |
| `sticker` | Optional | `API value` | Available when supplied by the API | Sticker information associated with the message or object. |
| `location` | Optional | `API value` | Available when supplied by the API | Location data associated with the object. |
| `contact` | Optional | `API value` | Available when supplied by the API | Contact data associated with the object. |
| `entities` | Derived | `Entities &#124; None` | `None` when the payload does not include the value | Text entities attached to the message. |
| `caption_entities` | Derived | `Entities &#124; None` | `None` when the payload does not include the value | Entities attached to a media caption. |
| `media_group_id` | Derived | `API value &#124; None` | `None` when the payload does not include the value | Identifier shared by messages in a media group. |
| `error_code` | Optional | `API value` | Available when supplied by the API | API error code, when returned. |
| `error_description` | Optional | `API value` | Available when supplied by the API | API error description, when returned. |

## `Sticker`

**Supported:** Bale, Rubika, Soroush

### Bale

**Source:** `bauson/bale/models.py`.

| Field name | Required/Optional | Type | Default / behavior | Description |
|---|---|---|---|---|
| `id` | Optional | `API value` | Available when supplied by the API | Object identifier supplied by the platform. |
| `unique_id` | Optional | `API value` | Available when supplied by the API | Stable identifier for the object. |
| `type` | Optional | `API value` | Available when supplied by the API | Platform-defined type or category. |
| `width` | Optional | `API value` | Available when supplied by the API | Media or image width. |
| `height` | Optional | `API value` | Available when supplied by the API | Media or image height. |
| `is_animated` | Optional | `API value` | Available when supplied by the API | Whether the object is animated. |
| `is_video` | Optional | `API value` | Available when supplied by the API | Whether the object is video. |
| `set_name` | Optional | `API value` | Available when supplied by the API | Set name value supplied by the platform. |
| `size` | Optional | `API value` | Available when supplied by the API | Size value supplied by the platform. |
| `thumb` | Derived | `Thumb` | Computed or normalized from the payload | Thumb value supplied by the platform. |

### Rubika

**Source:** `bauson/rubika/models.py`.

| Field name | Required/Optional | Type | Default / behavior | Description |
|---|---|---|---|---|
| `file` | Derived | `File &#124; None` | `None` when the payload does not include the value | File value supplied by the platform. |

### Soroush

**Source:** `bauson/soroush/models.py`.

| Field name | Required/Optional | Type | Default / behavior | Description |
|---|---|---|---|---|
| `thumb` | Derived | `PhotoSize &#124; None` | `None` when the payload does not include the value | Thumb value supplied by the platform. |
| `mask_position` | Derived | `MaskPosition &#124; None` | `None` when the payload does not include the value | Mask position value supplied by the platform. |

## `StickerSet`

**Supported:** Soroush

### Soroush

**Source:** `bauson/soroush/models.py`.

| Field name | Required/Optional | Type | Default / behavior | Description |
|---|---|---|---|---|
| `stickers` | Derived | `list[Sticker]` | Computed or normalized from the payload | Stickers value supplied by the platform. |
| `thumb` | Derived | `PhotoSize &#124; None` | `None` when the payload does not include the value | Thumb value supplied by the platform. |

## `SuccessfulPayment`

**Supported:** Bale

### Bale

**Source:** `bauson/bale/models.py`.

| Field name | Required/Optional | Type | Default / behavior | Description |
|---|---|---|---|---|
| `currency` | Optional | `API value` | Available when supplied by the API | Currency value supplied by the platform. |
| `total_amount` | Optional | `API value` | Available when supplied by the API | Total amount value supplied by the platform. |
| `invoice_payload` | Optional | `API value` | Available when supplied by the API | Invoice payload value supplied by the platform. |
| `telegram_payment_charge_id` | Optional | `API value` | Available when supplied by the API | Identifier for the associated telegram payment charge. |
| `provider_payment_charge_id` | Optional | `API value` | Available when supplied by the API | Identifier for the associated provider payment charge. |

## `Thumb`

**Supported:** Bale

### Bale

**Source:** `bauson/bale/models.py`.

| Field name | Required/Optional | Type | Default / behavior | Description |
|---|---|---|---|---|
| `id` | Optional | `API value` | Available when supplied by the API | Object identifier supplied by the platform. |
| `unique_id` | Optional | `API value` | Available when supplied by the API | Stable identifier for the object. |
| `width` | Optional | `API value` | Available when supplied by the API | Media or image width. |
| `height` | Optional | `API value` | Available when supplied by the API | Media or image height. |
| `size` | Optional | `API value` | Available when supplied by the API | Size value supplied by the platform. |

## `Update`

**Supported:** Bale, Rubika, Soroush

### Bale

**Source:** `bauson/bale/models.py`.

| Field name | Required/Optional | Type | Default / behavior | Description |
|---|---|---|---|---|
| `update_id` | Optional | `API value` | Available when supplied by the API | Identifier of the update. |
| `message_id` | Optional | `API value` | Available when supplied by the API | Identifier of the message. |
| `date` | Optional | `API value` | Available when supplied by the API | Date or timestamp associated with the object. |
| `text` | Optional | `API value` | Available when supplied by the API | Text content associated with the message or update. |
| `author` | Derived | `User` | Computed or normalized from the payload | User or sender object associated with the message. |
| `chat` | Derived | `Chat` | Computed or normalized from the payload | Chat object associated with the message. |
| `document` | Derived | `Document` | Computed or normalized from the payload | Document information associated with the message or object. |
| `audio` | Derived | `Audio` | Computed or normalized from the payload | Audio information associated with the message or object. |
| `voice` | Derived | `Voice` | Computed or normalized from the payload | Voice-message information associated with the message or object. |
| `entities` | Derived | `Entities` | Computed or normalized from the payload | Text entities attached to the message. |
| `reply_to_message` | Derived | `ReplyMessage` | Computed or normalized from the payload | Original message being replied to, when present. |
| `location` | Derived | `Location` | Computed or normalized from the payload | Location data associated with the object. |
| `contact` | Derived | `Contact` | Computed or normalized from the payload | Contact data associated with the object. |
| `callback_query` | Derived | `CallbackQuery` | Computed or normalized from the payload | Callback query value supplied by the platform. |
| `new_chat_members` | Derived | `list[User]` | Computed or normalized from the payload | New chat members value supplied by the platform. |
| `left_chat_member` | Derived | `User` | Computed or normalized from the payload | Left chat member value supplied by the platform. |
| `pre_checkout_query` | Derived | `PreCheckoutQuery` | Computed or normalized from the payload | Pre checkout query value supplied by the platform. |
| `caption` | Optional | `API value` | Available when supplied by the API | Caption associated with a media message. |
| `forward_origin` | Derived | `ForwardOrigin` | Computed or normalized from the payload | Information about the original sender or source of a forwarded message. |
| `forward_from` | Derived | `User` | Computed or normalized from the payload | Original sender of the forwarded message. |
| `forward_date` | Optional | `API value` | Available when supplied by the API | Date or timestamp of the forwarded message. |
| `photo` | Derived | `Photo` | Computed or normalized from the payload | Photo information associated with the message or object. |
| `animation` | Derived | `Media` | Computed or normalized from the payload | Animation information associated with the message or object. |
| `video` | Derived | `Media` | Computed or normalized from the payload | Video information associated with the message or object. |
| `sticker` | Derived | `Sticker` | Computed or normalized from the payload | Sticker information associated with the message or object. |
| `successful_payment` | Derived | `SuccessfulPayment` | Computed or normalized from the payload | Successful payment value supplied by the platform. |
| `invoice` | Derived | `Invoice` | Computed or normalized from the payload | Invoice value supplied by the platform. |
| `sender_chat` | Derived | `Chat` | Computed or normalized from the payload | Sender chat value supplied by the platform. |
| `caption_entities` | Derived | `Entities` | Computed or normalized from the payload | Entities attached to a media caption. |
| `message` | Derived | `ReplyMessage &#124; None` | `None` when the payload does not include the value | Message value supplied by the platform. |
| `edited_message` | Derived | `ReplyMessage &#124; None` | `None` when the payload does not include the value | Edited message value supplied by the platform. |
| `channel_post` | Derived | `ReplyMessage &#124; None` | `None` when the payload does not include the value | Channel post value supplied by the platform. |
| `edited_channel_post` | Derived | `ReplyMessage &#124; None` | `None` when the payload does not include the value | Edited channel post value supplied by the platform. |
| `web_app_data` | Derived | `WebAppData &#124; None` | `None` when the payload does not include the value | Web app data value supplied by the platform. |
| `user_id` | Derived | `API value` | Computed or normalized from the payload | Identifier of the user associated with the object. |
| `chat_id` | Derived | `API value` | Computed or normalized from the payload | Identifier of the chat associated with the object. |
| `chat_type` | Derived | `API value` | Computed or normalized from the payload | Platform-defined chat type. |

### Rubika

**Source:** `bauson/rubika/models.py`.

Unified Bauson Update for all Rubika webhook endpoint types.

| Field name | Required/Optional | Type | Default / behavior | Description |
|---|---|---|---|---|
| `endpoint_type` | Optional | `API value` | Available when supplied by the API | Platform-defined category for the associated endpoint. |
| `type` | Derived | `UpdateTypeEnum &#124; None` | `None` when the payload does not include the value | Platform-defined type or category. |
| `new_message` | Derived | `Message &#124; None` | `None` when the payload does not include the value | New message value supplied by the platform. |
| `updated_message` | Derived | `Message &#124; None` | `None` when the payload does not include the value | Updated message value supplied by the platform. |
| `event_data` | Derived | `EventData &#124; None` | `None` when the payload does not include the value | Event data value supplied by the platform. |
| `updated_payment` | Derived | `PaymentStatus &#124; None` | `None` when the payload does not include the value | Updated payment value supplied by the platform. |
| `message` | Derived | `ReplyMessage &#124; None` | `None` when the payload does not include the value | Message value supplied by the platform. |
| `edited_message` | Derived | `ReplyMessage &#124; None` | `None` when the payload does not include the value | Edited message value supplied by the platform. |
| `inline_message` | Derived | `InlineMessage &#124; None` | `None` when the payload does not include the value | Inline message value supplied by the platform. |
| `callback_query` | Derived | `CallbackQuery &#124; None` | `None` when the payload does not include the value | Callback query value supplied by the platform. |
| `inline_query` | Derived | `InlineQuery &#124; None` | `None` when the payload does not include the value | Inline query value supplied by the platform. |
| `selection_item` | Derived | `API value &#124; None` | `None` when the payload does not include the value | Selection item value supplied by the platform. |
| `selection_search` | Derived | `API value &#124; None` | `None` when the payload does not include the value | Selection search value supplied by the platform. |
| `message_id` | Optional | `API value` | Available when supplied by the API | Identifier of the message. |
| `text` | Optional | `API value` | Available when supplied by the API | Text content associated with the message or update. |
| `caption` | Derived | `API value &#124; None` | `None` when the payload does not include the value | Caption associated with a media message. |
| `user_id` | Optional | `API value` | Available when supplied by the API | Identifier of the user associated with the object. |
| `sender_id` | Optional | `API value` | Available when supplied by the API | Identifier of the user who sent the message. |
| `sender_type` | Optional | `API value` | Available when supplied by the API | Platform-defined category for the associated sender. |
| `chat_id` | Optional | `API value` | Available when supplied by the API | Identifier of the chat associated with the object. |
| `chat_type` | Derived | `ChatTypeEnum &#124; None` | `None` when the payload does not include the value | Platform-defined chat type. |
| `author` | Derived | `API value &#124; User &#124; None` | `None` when the payload does not include the value | User or sender object associated with the message. |
| `chat` | Derived | `Chat` | Computed or normalized from the payload | Chat object associated with the message. |
| `date` | Optional | `API value` | Available when supplied by the API | Date or timestamp associated with the object. |
| `time` | Optional | `API value` | Available when supplied by the API | Time or timestamp associated with the object. |
| `is_edited` | Derived | `API value &#124; None` | `None` when the payload does not include the value | Whether the message was edited. |
| `aux_data` | Derived | `API value &#124; API value &#124; None` | `None` when the payload does not include the value | Auxiliary data supplied with a message. |
| `metadata` | Derived | `API value &#124; None` | `None` when the payload does not include the value | Platform-specific metadata attached to the object. |
| `file` | Derived | `API value &#124; API value &#124; None` | `None` when the payload does not include the value | File value supplied by the platform. |
| `location` | Derived | `API value &#124; API value &#124; None` | `None` when the payload does not include the value | Location data associated with the object. |
| `contact` | Derived | `Contact &#124; None` | `None` when the payload does not include the value | Contact data associated with the object. |
| `sticker` | Derived | `API value &#124; None` | `None` when the payload does not include the value | Sticker information associated with the message or object. |
| `poll` | Derived | `API value &#124; None` | `None` when the payload does not include the value | Poll value supplied by the platform. |
| `live_location` | Derived | `API value &#124; None` | `None` when the payload does not include the value | Live location value supplied by the platform. |
| `forwarded_from` | Derived | `API value &#124; None` | `None` when the payload does not include the value | Information about the original sender or source of a forwarded message. |
| `forward_origin` | Derived | `API value &#124; None` | `None` when the payload does not include the value | Information about the original sender or source of a forwarded message. |
| `reply_to_message_id` | Derived | `API value &#124; None` | `None` when the payload does not include the value | Identifier of the message being replied to. |
| `reply_to_message` | Derived | `API value &#124; None` | `None` when the payload does not include the value | Original message being replied to, when present. |
| `document` | Derived | `API value &#124; None` | `None` when the payload does not include the value | Document information associated with the message or object. |
| `photo` | Derived | `API value &#124; None` | `None` when the payload does not include the value | Photo information associated with the message or object. |
| `image` | Derived | `API value` | Computed or normalized from the payload | Image value supplied by the platform. |
| `video` | Derived | `API value &#124; None` | `None` when the payload does not include the value | Video information associated with the message or object. |
| `audio` | Derived | `API value &#124; None` | `None` when the payload does not include the value | Audio information associated with the message or object. |
| `voice` | Derived | `API value` | Computed or normalized from the payload | Voice-message information associated with the message or object. |
| `animation` | Derived | `API value &#124; None` | `None` when the payload does not include the value | Animation information associated with the message or object. |
| `entities` | Derived | `API value` | Computed or normalized from the payload | Text entities attached to the message. |
| `caption_entities` | Derived | `API value` | Computed or normalized from the payload | Entities attached to a media caption. |

### Soroush

**Source:** `bauson/soroush/models.py`.

Incoming Soroush Plus update, exposing the same top-level conveniences as Bale.

| Field name | Required/Optional | Type | Default / behavior | Description |
|---|---|---|---|---|
| `update_id` | Optional | `API value` | Available when supplied by the API | Identifier of the update. |
| `message` | Derived | `Message &#124; None` | `None` when the payload does not include the value | Message value supplied by the platform. |
| `edited_message` | Derived | `Message &#124; None` | `None` when the payload does not include the value | Edited message value supplied by the platform. |
| `callback_query` | Derived | `CallbackQuery &#124; None` | `None` when the payload does not include the value | Callback query value supplied by the platform. |
| `author` | Derived | `User` | Computed or normalized from the payload | User or sender object associated with the message. |
| `chat` | Derived | `Chat` | Computed or normalized from the payload | Chat object associated with the message. |
| `message_id` | Optional | `API value` | Available when supplied by the API | Identifier of the message. |
| `date` | Optional | `API value` | Available when supplied by the API | Date or timestamp associated with the object. |
| `text` | Optional | `API value` | Available when supplied by the API | Text content associated with the message or update. |
| `caption` | Optional | `API value` | Available when supplied by the API | Caption associated with a media message. |
| `entities` | Derived | `API value &#124; None` | `None` when the payload does not include the value | Text entities attached to the message. |
| `caption_entities` | Derived | `API value &#124; None` | `None` when the payload does not include the value | Entities attached to a media caption. |
| `animation` | Optional | `API value` | Available when supplied by the API | Animation information associated with the message or object. |
| `audio` | Optional | `API value` | Available when supplied by the API | Audio information associated with the message or object. |
| `document` | Optional | `API value` | Available when supplied by the API | Document information associated with the message or object. |
| `photo` | Optional | `API value` | Available when supplied by the API | Photo information associated with the message or object. |
| `sticker` | Optional | `API value` | Available when supplied by the API | Sticker information associated with the message or object. |
| `video` | Optional | `API value` | Available when supplied by the API | Video information associated with the message or object. |
| `video_note` | Optional | `API value` | Available when supplied by the API | Video note value supplied by the platform. |
| `voice` | Optional | `API value` | Available when supplied by the API | Voice-message information associated with the message or object. |
| `contact` | Optional | `API value` | Available when supplied by the API | Contact data associated with the object. |
| `location` | Optional | `API value` | Available when supplied by the API | Location data associated with the object. |
| `reply_to_message` | Optional | `API value` | Available when supplied by the API | Original message being replied to, when present. |
| `forward_date` | Optional | `API value` | Available when supplied by the API | Date or timestamp of the forwarded message. |
| `forward_from` | Optional | `API value` | Available when supplied by the API | Original sender of the forwarded message. |
| `forward_from_chat` | Optional | `API value` | Available when supplied by the API | Original chat of the forwarded message. |
| `forward_from_message_id` | Optional | `API value` | Available when supplied by the API | Original message identifier in a forwarded message. |
| `forward_sender_name` | Optional | `API value` | Available when supplied by the API | Display name of the sender in a forwarded message. |
| `forward_signature` | Optional | `API value` | Available when supplied by the API | Signature associated with a forwarded message. |
| `via_bot` | Optional | `API value` | Available when supplied by the API | Bot through which the message was sent. |
| `media_group_id` | Optional | `API value` | Available when supplied by the API | Identifier shared by messages in a media group. |
| `edit_date` | Optional | `API value` | Available when supplied by the API | Edit timestamp, when available. |
| `has_protected_content` | Optional | `API value` | Available when supplied by the API | Whether the object has protected content. |
| `new_chat_title` | Optional | `API value` | Available when supplied by the API | New chat title value supplied by the platform. |
| `new_chat_photo` | Optional | `API value` | Available when supplied by the API | New chat photo value supplied by the platform. |
| `pinned_message` | Optional | `API value` | Available when supplied by the API | Pinned message associated with the chat. |
| `reply_markup` | Optional | `API value` | Available when supplied by the API | Keyboard or reply markup associated with the message. |
| `user_id` | Derived | `API value` | Computed or normalized from the payload | Identifier of the user associated with the object. |
| `chat_id` | Derived | `API value` | Computed or normalized from the payload | Identifier of the chat associated with the object. |
| `chat_type` | Derived | `API value` | Computed or normalized from the payload | Platform-defined chat type. |

## `UpdatesPage`

**Supported:** Rubika

### Rubika

**Source:** `bauson/rubika/models.py`.

| Field name | Required/Optional | Type | Default / behavior | Description |
|---|---|---|---|---|
| `updates` | Derived | `list[Update]` | Computed or normalized from the payload | Collection of updates in the response. |
| `next_offset_id` | Optional | `API value` | Available when supplied by the API | Identifier for the associated next offset. |

## `UploadResult`

**Supported:** Rubika

### Rubika

**Source:** `bauson/rubika/models.py`.

| Field name | Required/Optional | Type | Default / behavior | Description |
|---|---|---|---|---|
| `file_id` | Derived | `API value` | Computed or normalized from the payload | Platform identifier used to refer to the file. |
| `upload_url` | Derived | `API value` | Computed or normalized from the payload | Upload url value supplied by the platform. |

## `User`

**Supported:** Bale, Rubika, Soroush

### Bale

**Source:** `bauson/bale/models.py`.

| Field name | Required/Optional | Type | Default / behavior | Description |
|---|---|---|---|---|
| `id` | Optional | `API value` | Available when supplied by the API | Object identifier supplied by the platform. |
| `is_bot` | Optional | `API value` | Available when supplied by the API | Whether the user represents a bot. |
| `first_name` | Optional | `API value` | Available when supplied by the API | First name, when available. |
| `last_name` | Optional | `API value` | Available when supplied by the API | Last name, when available. |
| `full_name` | Optional | `API value` | Available when supplied by the API | Name composed from the first and last name. |
| `username` | Optional | `API value` | Available when supplied by the API | Username value, when available. |

### Rubika

**Source:** `bauson/rubika/models.py`.

User identity exposed in the same role as Bale's User model.

| Field name | Required/Optional | Type | Default / behavior | Description |
|---|---|---|---|---|
| `id` | Derived | `API value` | Computed or normalized from the payload | Object identifier supplied by the platform. |

### Soroush

**Source:** `bauson/soroush/models.py`.

| Field name | Required/Optional | Type | Default / behavior | Description |
|---|---|---|---|---|
| `id` | Optional | `API value` | Available when supplied by the API | Object identifier supplied by the platform. |
| `is_bot` | Optional | `API value` | Available when supplied by the API | Whether the user represents a bot. |
| `first_name` | Optional | `API value` | Available when supplied by the API | First name, when available. |
| `last_name` | Optional | `API value` | Available when supplied by the API | Last name, when available. |
| `full_name` | Optional | `API value` | Available when supplied by the API | Name composed from the first and last name. |
| `username` | Optional | `API value` | Available when supplied by the API | Username value, when available. |
| `language_code` | Optional | `API value` | Available when supplied by the API | Language code value supplied by the platform. |
| `can_join_groups` | Optional | `API value` | Available when supplied by the API | Whether the bot can be added to groups. |
| `can_read_all_group_messages` | Optional | `API value` | Available when supplied by the API | Whether the bot can read all group messages. |
| `supports_inline_queries` | Optional | `API value` | Available when supplied by the API | Whether inline queries are supported. |

## `UserProfilePhotos`

**Supported:** Soroush

### Soroush

**Source:** `bauson/soroush/models.py`.

| Field name | Required/Optional | Type | Default / behavior | Description |
|---|---|---|---|---|
| `total_count` | Optional | `API value` | Available when supplied by the API | Total number of items. |
| `photos` | Derived | `list[list[PhotoSize]]` | Computed or normalized from the payload | Collection of photo sizes. |

## `Video`

**Supported:** Soroush

### Soroush

**Source:** `bauson/soroush/models.py`.

| Field name | Required/Optional | Type | Default / behavior | Description |
|---|---|---|---|---|
| `*` | Dynamic | `API value` | Depends on the returned payload | This wrapper preserves platform response fields; the exact field names and values depend on the API response. |

## `VideoNote`

**Supported:** Soroush

### Soroush

**Source:** `bauson/soroush/models.py`.

| Field name | Required/Optional | Type | Default / behavior | Description |
|---|---|---|---|---|
| `*` | Dynamic | `API value` | Depends on the returned payload | This wrapper preserves platform response fields; the exact field names and values depend on the API response. |

## `Voice`

**Supported:** Bale, Soroush

### Bale

**Source:** `bauson/bale/models.py`.

| Field name | Required/Optional | Type | Default / behavior | Description |
|---|---|---|---|---|
| `id` | Optional | `API value` | Available when supplied by the API | Object identifier supplied by the platform. |
| `unique_id` | Optional | `API value` | Available when supplied by the API | Stable identifier for the object. |
| `duration` | Optional | `API value` | Available when supplied by the API | Media duration, when supplied. |
| `mime_type` | Optional | `API value` | Available when supplied by the API | Platform-defined category for the associated mime. |
| `size` | Optional | `API value` | Available when supplied by the API | Size value supplied by the platform. |

### Soroush

**Source:** `bauson/soroush/models.py`.

| Field name | Required/Optional | Type | Default / behavior | Description |
|---|---|---|---|---|
| `*` | Dynamic | `API value` | Depends on the returned payload | This wrapper preserves platform response fields; the exact field names and values depend on the API response. |

## `WebAppData`

**Supported:** Bale

### Bale

**Source:** `bauson/bale/models.py`.

| Field name | Required/Optional | Type | Default / behavior | Description |
|---|---|---|---|---|
| `data` | Optional | `API value` | Available when supplied by the API | Data value supplied by the platform. |
| `button_text` | Optional | `API value` | Available when supplied by the API | Button text value supplied by the platform. |

## `WebhookInfo`

**Supported:** Bale, Soroush

### Bale

**Source:** `bauson/bale/models.py`.

| Field name | Required/Optional | Type | Default / behavior | Description |
|---|---|---|---|---|
| `ok` | Optional | `API value` | Available when supplied by the API | Whether the API operation succeeded. |
| `url` | Optional | `API value` | Available when supplied by the API | URL associated with the object. |
| `has_custom_certificate` | Optional | `API value` | Available when supplied by the API | Whether a custom webhook certificate is configured. |
| `pending_update_count` | Optional | `API value` | Available when supplied by the API | Number of pending updates, when supplied. |
| `error_code` | Optional | `API value` | Available when supplied by the API | API error code, when returned. |
| `error_description` | Optional | `API value` | Available when supplied by the API | API error description, when returned. |

### Soroush

**Source:** `bauson/soroush/models.py`.

| Field name | Required/Optional | Type | Default / behavior | Description |
|---|---|---|---|---|
| `ok` | Optional | `API value` | Available when supplied by the API | Whether the API operation succeeded. |
| `url` | Optional | `API value` | Available when supplied by the API | URL associated with the object. |
| `has_custom_certificate` | Optional | `API value` | Available when supplied by the API | Whether a custom webhook certificate is configured. |
| `pending_update_count` | Optional | `API value` | Available when supplied by the API | Number of pending updates, when supplied. |
| `ip_address` | Optional | `API value` | Available when supplied by the API | Ip address value supplied by the platform. |
| `last_error_date` | Optional | `API value` | Available when supplied by the API | Date or timestamp for the associated last error. |
| `last_error_message` | Optional | `API value` | Available when supplied by the API | Last error message value supplied by the platform. |
| `max_connections` | Optional | `API value` | Available when supplied by the API | Max connections value supplied by the platform. |
| `allowed_updates` | Optional | `API value` | Available when supplied by the API | Allowed updates value supplied by the platform. |
| `error_code` | Optional | `API value` | Available when supplied by the API | API error code, when returned. |
| `error_description` | Optional | `API value` | Available when supplied by the API | API error description, when returned. |
