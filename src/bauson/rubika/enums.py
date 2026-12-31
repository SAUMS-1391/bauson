"""Enums exposed by the official Rubika Bot API documentation."""
from enum import Enum


class ActionsEnum(Enum):
    """Bauson-compatible action names (Rubika Bot API support is limited)."""
    TYPING = 'typing'
    UPLOAD_PHOTO = 'upload_photo'
    RECORD_VIDEO = 'record_video'
    UPLOAD_VIDEO = 'upload_video'
    RECORD_VOICE = 'record_voice'
    UPLOAD_VOICE = 'upload_voice'
    CHOOSE_STICKER = 'choose_sticker'


class Types(Enum):
    """Shared Bauson media type names."""
    photo = 'photo'
    video = 'video'
    document = 'document'
    text = 'text'


class _StrEnum(str, Enum):
    def __str__(self):
        return self.value


class ChatTypeEnum(_StrEnum):
    User = "User"
    Bot = "Bot"
    Group = "Group"
    Channel = "Channel"


class FileTypeEnum(_StrEnum):
    File = "File"
    Image = "Image"
    Voice = "Voice"
    Video = "Video"
    Music = "Music"
    Gif = "Gif"


class ForwardedFromEnum(_StrEnum):
    User = "User"
    Channel = "Channel"
    Bot = "Bot"


class ButtonTypeEnum(_StrEnum):
    Simple = "Simple"
    Selection = "Selection"
    Calendar = "Calendar"
    NumberPicker = "NumberPicker"
    StringPicker = "StringPicker"
    Location = "Location"
    Payment = "Payment"
    CameraImage = "CameraImage"
    CameraVideo = "CameraVideo"
    GalleryImage = "GalleryImage"
    GalleryVideo = "GalleryVideo"
    File = "File"
    Audio = "Audio"
    RecordAudio = "RecordAudio"
    MyPhoneNumber = "MyPhoneNumber"
    MyLocation = "MyLocation"
    Textbox = "Textbox"
    Link = "Link"
    AskMyPhoneNumber = "AskMyPhoneNumber"
    AskLocation = "AskLocation"
    Barcode = "Barcode"

    AskMyLocation = "AskLocation"


class PaymentStatusEnum(_StrEnum):
    """Values shown in the official models reference's payment-status table."""
    Paid = "Paid"
    NotPaid = "NotPaid"


class PollStatusEnum(_StrEnum):
    Open = "Open"
    Closed = "Closed"


class LiveLocationStatusEnum(_StrEnum):
    Stopped = "Stopped"
    Live = "Live"


class ButtonSelectionTypeEnum(_StrEnum):
    TextOnly = "TextOnly"
    TextImgThu = "TextImgThu"
    TextImgBig = "TextImgBig"


class ButtonSelectionSearchEnum(_StrEnum):
    None_ = "None"
    Local = "Local"
    Api = "Api"


class ButtonSelectionGetEnum(_StrEnum):
    Local = "Local"
    Api = "Api"


class ButtonCalendarTypeEnum(_StrEnum):
    DatePersian = "DatePersian"
    DateGregorian = "DateGregorian"


class ButtonTextboxTypeKeypadEnum(_StrEnum):
    String = "String"
    Number = "Number"


class ButtonTextboxTypeLineEnum(_StrEnum):
    SingleLine = "SingleLine"
    MultiLine = "MultiLine"


class ButtonLocationTypeEnum(_StrEnum):
    Picker = "Picker"
    View = "View"


class MessageSenderEnum(_StrEnum):
    User = "User"
    Bot = "Bot"


class UpdateTypeEnum(_StrEnum):
    UpdatedMessage = "UpdatedMessage"
    NewMessage = "NewMessage"
    RemovedMessage = "RemovedMessage"
    StartedBot = "StartedBot"
    StoppedBot = "StoppedBot"
    UpdatedPayment = "UpdatedPayment"


class ChatKeypadTypeEnum(_StrEnum):
    None_ = "None"
    New = "New"
    Remove = "Remove"


class UpdateEndpointTypeEnum(_StrEnum):
    ReceiveUpdate = "ReceiveUpdate"
    ReceiveInlineMessage = "ReceiveInlineMessage"
    ReceiveQuery = "ReceiveQuery"
    GetSelectionItem = "GetSelectionItem"
    SearchSelectionItems = "SearchSelectionItems"


class MetadataTypeEnum(_StrEnum):
    Bold = "Bold"
    Italic = "Italic"
    Mono = "Mono"
    Underline = "Underline"
    Strike = "Strike"
    Spoiler = "Spoiler"
    Link = "Link"
    MentionText = "MentionText"
    Pre = "Pre"
    Quote = "Quote"


class EventTypeEnum(_StrEnum):
    BotJoined = "BotJoined"
    BotRemoved = "BotRemoved"
    BotPermissionsChanged = "BotPermissionsChanged"


class EventJoinTypeEnum(_StrEnum):
    Member = "Member"
    Admin = "Admin"


class EnumChatAccess(_StrEnum):
    SendMessages = "SendMessages"
    EditMyMessages = "EditMyMessages"
    EditAllMessages = "EditAllMessages"
    DeleteGlobalAllMessages = "DeleteGlobalAllMessages"
    ViewMembers = "ViewMembers"
    BanMember = "BanMember"




ChatAccessEnum = EnumChatAccess
