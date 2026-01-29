from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

def time_keyboard():
    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(text="10:00", callback_data="time_10"),
                InlineKeyboardButton(text="11:00", callback_data="time_11")
            ],
            [
                InlineKeyboardButton(text="12:00", callback_data="time_12"),
                InlineKeyboardButton(text="13:00", callback_data="time_13")
            ]
        ]
    )
    return keyboard

def confirm_keyboard():
    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(text="✅ Подтвердить", callback_data="confirm_yes"),
                InlineKeyboardButton(text="❌ Отменить", callback_data="confirm_no")
            ]
        ]
    )
    return keyboard
