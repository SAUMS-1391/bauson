## Table of Contents

| Component | Supported |
|---|---|
| [`BotCommand`](#botcommand) | Bale, Rubika, Soroush |
| [`ButtonCalendar`](#buttoncalendar) | Rubika |
| [`ButtonLocation`](#buttonlocation) | Rubika |
| [`ButtonNumberPicker`](#buttonnumberpicker) | Rubika |
| [`ButtonSelection`](#buttonselection) | Rubika |
| [`ButtonSelectionItem`](#buttonselectionitem) | Rubika |
| [`ButtonStringPicker`](#buttonstringpicker) | Rubika |
| [`ButtonTextbox`](#buttontextbox) | Rubika |
| [`InLine`](#inline) | Bale, Rubika, Soroush |
| [`InLineButton`](#inlinebutton) | Bale, Rubika, Soroush |
| [`InLineRow`](#inlinerow) | Bale, Rubika, Soroush |
| [`InputFile`](#inputfile) | Bale, Rubika, Soroush |
| [`Keyboard`](#keyboard) | Bale, Rubika, Soroush |
| [`KeyboardButton`](#keyboardbutton) | Bale, Rubika, Soroush |
| [`KeyboardRow`](#keyboardrow) | Bale, Rubika, Soroush |
| [`Metadata`](#metadata) | Rubika |
| [`MetadataPart`](#metadatapart) | Rubika |
| [`ReplyKeyboardRemove`](#replykeyboardremove) | Bale, Rubika, Soroush |

# Keyboards

Unified inventory of keyboard-related classes declared in the platform `keyboards.py` files. Class names are deduplicated; constructor signatures preserve platform-specific options.

The constructor signatures below are retained per platform. Parameter types and descriptions are marked as unavailable when the supplied reference does not specify them; they are not inferred.

## `BotCommand`

**Supported:** Bale, Rubika, Soroush

**Constructor signatures**

| Platform | Signature |
| --- | --- |
| Bale | `BotCommand(command, description)` |
| Rubika | `BotCommand(command, description)` |
| Soroush | `BotCommand(command, description)` |

**Parameters**

| Parameter name | Required/Optional | Type | Default | Description |
| --- | --- | --- | --- | --- |
| `command` | Required | Not annotated in constructor signature | — | Not documented in the supplied reference. |
| `description` | Required | Not annotated in constructor signature | — | Not documented in the supplied reference. |

## `ButtonCalendar`

**Supported:** Rubika

**Constructor signatures**

| Platform | Signature |
| --- | --- |
| Rubika | `ButtonCalendar(type=ButtonCalendarTypeEnum.DateGregorian, default_value=None, min_year=None, max_year=None, title=None)` |

**Parameters**

| Parameter name | Required/Optional | Type | Default | Description |
| --- | --- | --- | --- | --- |
| `type` | Optional | Not annotated in constructor signature | ButtonCalendarTypeEnum.DateGregorian | Not documented in the supplied reference. |
| `default_value` | Optional | Not annotated in constructor signature | None | Not documented in the supplied reference. |
| `min_year` | Optional | Not annotated in constructor signature | None | Not documented in the supplied reference. |
| `max_year` | Optional | Not annotated in constructor signature | None | Not documented in the supplied reference. |
| `title` | Optional | Not annotated in constructor signature | None | Not documented in the supplied reference. |

## `ButtonLocation`

**Supported:** Rubika

**Constructor signatures**

| Platform | Signature |
| --- | --- |
| Rubika | `ButtonLocation(type=ButtonLocationTypeEnum.Picker, default_pointer_location=None, default_map_location=None, title=None, location_image_url=None)` |

**Parameters**

| Parameter name | Required/Optional | Type | Default | Description |
| --- | --- | --- | --- | --- |
| `type` | Optional | Not annotated in constructor signature | ButtonLocationTypeEnum.Picker | Not documented in the supplied reference. |
| `default_pointer_location` | Optional | Not annotated in constructor signature | None | Not documented in the supplied reference. |
| `default_map_location` | Optional | Not annotated in constructor signature | None | Not documented in the supplied reference. |
| `title` | Optional | Not annotated in constructor signature | None | Not documented in the supplied reference. |
| `location_image_url` | Optional | Not annotated in constructor signature | None | Not documented in the supplied reference. |

## `ButtonNumberPicker`

**Supported:** Rubika

**Constructor signatures**

| Platform | Signature |
| --- | --- |
| Rubika | `ButtonNumberPicker(min_value, max_value, default_value=None, title=None)` |

**Parameters**

| Parameter name | Required/Optional | Type | Default | Description |
| --- | --- | --- | --- | --- |
| `min_value` | Required | Not annotated in constructor signature | — | Not documented in the supplied reference. |
| `max_value` | Required | Not annotated in constructor signature | — | Not documented in the supplied reference. |
| `default_value` | Optional | Not annotated in constructor signature | None | Not documented in the supplied reference. |
| `title` | Optional | Not annotated in constructor signature | None | Not documented in the supplied reference. |

## `ButtonSelection`

**Supported:** Rubika

**Constructor signatures**

| Platform | Signature |
| --- | --- |
| Rubika | `ButtonSelection(selection_id, items=None, search_type=None, get_type=None, is_multi_selection=False, columns_count=None, title=None)` |

**Parameters**

| Parameter name | Required/Optional | Type | Default | Description |
| --- | --- | --- | --- | --- |
| `selection_id` | Required | Not annotated in constructor signature | — | Not documented in the supplied reference. |
| `items` | Optional | Not annotated in constructor signature | None | Not documented in the supplied reference. |
| `search_type` | Optional | Not annotated in constructor signature | None | Not documented in the supplied reference. |
| `get_type` | Optional | Not annotated in constructor signature | None | Not documented in the supplied reference. |
| `is_multi_selection` | Optional | Not annotated in constructor signature | False | Not documented in the supplied reference. |
| `columns_count` | Optional | Not annotated in constructor signature | None | Not documented in the supplied reference. |
| `title` | Optional | Not annotated in constructor signature | None | Not documented in the supplied reference. |

## `ButtonSelectionItem`

**Supported:** Rubika

**Constructor signatures**

| Platform | Signature |
| --- | --- |
| Rubika | `ButtonSelectionItem(text, image_url=None, type=ButtonSelectionTypeEnum.TextOnly)` |

**Parameters**

| Parameter name | Required/Optional | Type | Default | Description |
| --- | --- | --- | --- | --- |
| `text` | Required | Not annotated in constructor signature | — | Not documented in the supplied reference. |
| `image_url` | Optional | Not annotated in constructor signature | None | Not documented in the supplied reference. |
| `type` | Optional | Not annotated in constructor signature | ButtonSelectionTypeEnum.TextOnly | Not documented in the supplied reference. |

## `ButtonStringPicker`

**Supported:** Rubika

**Constructor signatures**

| Platform | Signature |
| --- | --- |
| Rubika | `ButtonStringPicker(items, default_value=None, title=None)` |

**Parameters**

| Parameter name | Required/Optional | Type | Default | Description |
| --- | --- | --- | --- | --- |
| `items` | Required | Not annotated in constructor signature | — | Not documented in the supplied reference. |
| `default_value` | Optional | Not annotated in constructor signature | None | Not documented in the supplied reference. |
| `title` | Optional | Not annotated in constructor signature | None | Not documented in the supplied reference. |

## `ButtonTextbox`

**Supported:** Rubika

**Constructor signatures**

| Platform | Signature |
| --- | --- |
| Rubika | `ButtonTextbox(type_line=None, type_keypad=None, place_holder=None, title=None, default_value=None)` |

**Parameters**

| Parameter name | Required/Optional | Type | Default | Description |
| --- | --- | --- | --- | --- |
| `type_line` | Optional | Not annotated in constructor signature | None | Not documented in the supplied reference. |
| `type_keypad` | Optional | Not annotated in constructor signature | None | Not documented in the supplied reference. |
| `place_holder` | Optional | Not annotated in constructor signature | None | Not documented in the supplied reference. |
| `title` | Optional | Not annotated in constructor signature | None | Not documented in the supplied reference. |
| `default_value` | Optional | Not annotated in constructor signature | None | Not documented in the supplied reference. |

## `InLine`

**Supported:** Bale, Rubika, Soroush

**Constructor signatures**

| Platform | Signature |
| --- | --- |
| Bale | `InLine(*rows)` |
| Rubika | `InLine(*rows)` |
| Soroush | `InLine(*rows)` |

**Parameters**

| Parameter name | Required/Optional | Type | Default | Description |
| --- | --- | --- | --- | --- |
| `rows` | Optional | Not annotated in constructor signature | Variadic | Not documented in the supplied reference. |

## `InLineButton`

**Supported:** Bale, Rubika, Soroush

**Constructor signatures**

| Platform | Signature |
| --- | --- |
| Bale | `InLineButton(text, url=None, callback_data=None, copy_text=None, web_app=None, style=None, disabled=None)` |
| Rubika | `InLineButton(text, url=None, callback_data=None, copy_text=None, web_app=None, style=None, disabled=None, *, id=None, type=ButtonTypeEnum.Simple, button_selection=None, button_calendar=None, button_number_picker=None, button_string_picker=None, button_location=None, button_textbox=None, attribute=None, request_contact=False, request_location=False)` |
| Soroush | `InLineButton(text, url=None, callback_data=None, **unsupported)` |

**Parameters**

| Parameter name | Required/Optional | Type | Default | Description |
| --- | --- | --- | --- | --- |
| `text` | Required | Not annotated in constructor signature | — | Not documented in the supplied reference. |
| `url` | Optional | Not annotated in constructor signature | None | Not documented in the supplied reference. |
| `callback_data` | Optional | Not annotated in constructor signature | None | Not documented in the supplied reference. |
| `copy_text` | Optional | Not annotated in constructor signature | None | Not documented in the supplied reference. Listed for Bale, Rubika; not listed for Soroush. |
| `web_app` | Optional | Not annotated in constructor signature | None | Not documented in the supplied reference. Listed for Bale, Rubika; not listed for Soroush. |
| `style` | Optional | Not annotated in constructor signature | None | Not documented in the supplied reference. Listed for Bale, Rubika; not listed for Soroush. |
| `disabled` | Optional | Not annotated in constructor signature | None | Not documented in the supplied reference. Listed for Bale, Rubika; not listed for Soroush. |
| `id` | Optional | Not annotated in constructor signature | None | Not documented in the supplied reference. Listed for Rubika; not listed for Bale, Soroush. |
| `type` | Optional | Not annotated in constructor signature | ButtonTypeEnum.Simple | Not documented in the supplied reference. Listed for Rubika; not listed for Bale, Soroush. |
| `button_selection` | Optional | Not annotated in constructor signature | None | Not documented in the supplied reference. Listed for Rubika; not listed for Bale, Soroush. |
| `button_calendar` | Optional | Not annotated in constructor signature | None | Not documented in the supplied reference. Listed for Rubika; not listed for Bale, Soroush. |
| `button_number_picker` | Optional | Not annotated in constructor signature | None | Not documented in the supplied reference. Listed for Rubika; not listed for Bale, Soroush. |
| `button_string_picker` | Optional | Not annotated in constructor signature | None | Not documented in the supplied reference. Listed for Rubika; not listed for Bale, Soroush. |
| `button_location` | Optional | Not annotated in constructor signature | None | Not documented in the supplied reference. Listed for Rubika; not listed for Bale, Soroush. |
| `button_textbox` | Optional | Not annotated in constructor signature | None | Not documented in the supplied reference. Listed for Rubika; not listed for Bale, Soroush. |
| `attribute` | Optional | Not annotated in constructor signature | None | Not documented in the supplied reference. Listed for Rubika; not listed for Bale, Soroush. |
| `request_contact` | Optional | Not annotated in constructor signature | False | Not documented in the supplied reference. Listed for Rubika; not listed for Bale, Soroush. |
| `request_location` | Optional | Not annotated in constructor signature | False | Not documented in the supplied reference. Listed for Rubika; not listed for Bale, Soroush. |
| `unsupported` | Optional | Not annotated in constructor signature | Variadic | Not documented in the supplied reference. Listed for Soroush; not listed for Bale, Rubika. |

## `InLineRow`

**Supported:** Bale, Rubika, Soroush

**Constructor signatures**

| Platform | Signature |
| --- | --- |
| Bale | `InLineRow(*buttons)` |
| Rubika | `InLineRow(*buttons)` |
| Soroush | `InLineRow(*buttons)` |

**Parameters**

| Parameter name | Required/Optional | Type | Default | Description |
| --- | --- | --- | --- | --- |
| `buttons` | Optional | Not annotated in constructor signature | Variadic | Not documented in the supplied reference. |

## `InputFile`

**Supported:** Bale, Rubika, Soroush

**Constructor signatures**

| Platform | Signature |
| --- | --- |
| Bale | `InputFile(kind, value)` |
| Rubika | `InputFile(kind, value)` |
| Soroush | `InputFile(kind, value)` |

**Parameters**

| Parameter name | Required/Optional | Type | Default | Description |
| --- | --- | --- | --- | --- |
| `kind` | Required | Not annotated in constructor signature | — | Not documented in the supplied reference. |
| `value` | Required | Not annotated in constructor signature | — | Not documented in the supplied reference. |

## `Keyboard`

**Supported:** Bale, Rubika, Soroush

**Constructor signatures**

| Platform | Signature |
| --- | --- |
| Bale | `Keyboard(*rows, one_time=False, resize=True, selective=False)` |
| Rubika | `Keyboard(*rows, one_time=False, resize=True, selective=False)` |
| Soroush | `Keyboard(*rows, one_time=False, resize=True, input_field_placeholder=None, **unsupported)` |

**Parameters**

| Parameter name | Required/Optional | Type | Default | Description |
| --- | --- | --- | --- | --- |
| `rows` | Optional | Not annotated in constructor signature | Variadic | Not documented in the supplied reference. |
| `one_time` | Optional | Not annotated in constructor signature | False | Not documented in the supplied reference. |
| `resize` | Optional | Not annotated in constructor signature | True | Not documented in the supplied reference. |
| `selective` | Optional | Not annotated in constructor signature | False | Not documented in the supplied reference. Listed for Bale, Rubika; not listed for Soroush. |
| `input_field_placeholder` | Optional | Not annotated in constructor signature | None | Not documented in the supplied reference. Listed for Soroush; not listed for Bale, Rubika. |
| `unsupported` | Optional | Not annotated in constructor signature | Variadic | Not documented in the supplied reference. Listed for Soroush; not listed for Bale, Rubika. |

## `KeyboardButton`

**Supported:** Bale, Rubika, Soroush

**Constructor signatures**

| Platform | Signature |
| --- | --- |
| Bale | `KeyboardButton(text, callback_data=None, attribute=None, *, request_contact=False, request_location=False, url=None, style=None, disabled=None, web_app=None, copy_text=None)` |
| Rubika | `KeyboardButton(text, callback_data=None, attribute=None, *, request_contact=False, request_location=False, url=None, style=None, disabled=None, web_app=None, copy_text=None, id=None, type=ButtonTypeEnum.Simple, button_selection=None, button_calendar=None, button_number_picker=None, button_string_picker=None, button_location=None, button_textbox=None)` |
| Soroush | `KeyboardButton(text, callback_data=None, attribute=None, *, request_contact=False, request_location=False, **unsupported)` |

**Parameters**

| Parameter name | Required/Optional | Type | Default | Description |
| --- | --- | --- | --- | --- |
| `text` | Required | Not annotated in constructor signature | — | Not documented in the supplied reference. |
| `callback_data` | Optional | Not annotated in constructor signature | None | Not documented in the supplied reference. |
| `attribute` | Optional | Not annotated in constructor signature | None | Not documented in the supplied reference. |
| `request_contact` | Optional | Not annotated in constructor signature | False | Not documented in the supplied reference. |
| `request_location` | Optional | Not annotated in constructor signature | False | Not documented in the supplied reference. |
| `url` | Optional | Not annotated in constructor signature | None | Not documented in the supplied reference. Listed for Bale, Rubika; not listed for Soroush. |
| `style` | Optional | Not annotated in constructor signature | None | Not documented in the supplied reference. Listed for Bale, Rubika; not listed for Soroush. |
| `disabled` | Optional | Not annotated in constructor signature | None | Not documented in the supplied reference. Listed for Bale, Rubika; not listed for Soroush. |
| `web_app` | Optional | Not annotated in constructor signature | None | Not documented in the supplied reference. Listed for Bale, Rubika; not listed for Soroush. |
| `copy_text` | Optional | Not annotated in constructor signature | None | Not documented in the supplied reference. Listed for Bale, Rubika; not listed for Soroush. |
| `id` | Optional | Not annotated in constructor signature | None | Not documented in the supplied reference. Listed for Rubika; not listed for Bale, Soroush. |
| `type` | Optional | Not annotated in constructor signature | ButtonTypeEnum.Simple | Not documented in the supplied reference. Listed for Rubika; not listed for Bale, Soroush. |
| `button_selection` | Optional | Not annotated in constructor signature | None | Not documented in the supplied reference. Listed for Rubika; not listed for Bale, Soroush. |
| `button_calendar` | Optional | Not annotated in constructor signature | None | Not documented in the supplied reference. Listed for Rubika; not listed for Bale, Soroush. |
| `button_number_picker` | Optional | Not annotated in constructor signature | None | Not documented in the supplied reference. Listed for Rubika; not listed for Bale, Soroush. |
| `button_string_picker` | Optional | Not annotated in constructor signature | None | Not documented in the supplied reference. Listed for Rubika; not listed for Bale, Soroush. |
| `button_location` | Optional | Not annotated in constructor signature | None | Not documented in the supplied reference. Listed for Rubika; not listed for Bale, Soroush. |
| `button_textbox` | Optional | Not annotated in constructor signature | None | Not documented in the supplied reference. Listed for Rubika; not listed for Bale, Soroush. |
| `unsupported` | Optional | Not annotated in constructor signature | Variadic | Not documented in the supplied reference. Listed for Soroush; not listed for Bale, Rubika. |

## `KeyboardRow`

**Supported:** Bale, Rubika, Soroush

**Constructor signatures**

| Platform | Signature |
| --- | --- |
| Bale | `KeyboardRow(*buttons)` |
| Rubika | `KeyboardRow(*buttons)` |
| Soroush | `KeyboardRow(*buttons)` |

**Parameters**

| Parameter name | Required/Optional | Type | Default | Description |
| --- | --- | --- | --- | --- |
| `buttons` | Optional | Not annotated in constructor signature | Variadic | Not documented in the supplied reference. |

## `Metadata`

**Supported:** Rubika

**Constructor signatures**

| Platform | Signature |
| --- | --- |
| Rubika | `Metadata(*parts)` |

**Parameters**

| Parameter name | Required/Optional | Type | Default | Description |
| --- | --- | --- | --- | --- |
| `parts` | Optional | Not annotated in constructor signature | Variadic | Not documented in the supplied reference. |

## `MetadataPart`

**Supported:** Rubika

**Constructor signatures**

| Platform | Signature |
| --- | --- |
| Rubika | `MetadataPart(type, from_index, length, *, link_url=None, mention_text_user_id=None)` |

**Parameters**

| Parameter name | Required/Optional | Type | Default | Description |
| --- | --- | --- | --- | --- |
| `type` | Required | Not annotated in constructor signature | — | Not documented in the supplied reference. |
| `from_index` | Required | Not annotated in constructor signature | — | Not documented in the supplied reference. |
| `length` | Required | Not annotated in constructor signature | — | Not documented in the supplied reference. |
| `link_url` | Optional | Not annotated in constructor signature | None | Not documented in the supplied reference. |
| `mention_text_user_id` | Optional | Not annotated in constructor signature | None | Not documented in the supplied reference. |

## `ReplyKeyboardRemove`

**Supported:** Bale, Rubika, Soroush

**Constructor signatures**

| Platform | Signature |
| --- | --- |
| Bale | `ReplyKeyboardRemove(selective=False)` |
| Rubika | `ReplyKeyboardRemove(selective=False)` |
| Soroush | `ReplyKeyboardRemove()` |

**Parameters**

| Parameter name | Required/Optional | Type | Default | Description |
| --- | --- | --- | --- | --- |
| `selective` | Optional | Not annotated in constructor signature | False | Not documented in the supplied reference. Listed for Bale, Rubika; not listed for Soroush. |
