from aiogram.types import ReplyKeyboardMarkup, KeyboardButton
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton


def menu():
    btn = KeyboardButton(text="👤 About ME")
    btn_2 = KeyboardButton(text="🔗 Media URL")
    btn_3 = KeyboardButton(text="👨‍🏫 My teacher")

    rkm = ReplyKeyboardMarkup(
        keyboard=[
            [
                btn, btn_2, btn_3,
            ]
        ],
        resize_keyboard=True, one_time_keyboard=True
    )
    return rkm


def about():
    btn1 = InlineKeyboardButton(text="Text", callback_data="Text")
    btn2 = InlineKeyboardButton(text="Photo", callback_data="Photo")
    btn3 = InlineKeyboardButton(text="Back", callback_data="back_about")

    ikm = InlineKeyboardMarkup(
        inline_keyboard=[
            [btn1, btn2],
            [btn3],
        ]
    )
    return ikm


def photo_ali():
    btn1 = InlineKeyboardButton(text="👍 Like", callback_data="like")
    btn2 = InlineKeyboardButton(text="👎 Dislike", callback_data="dislike")
    btn3 = InlineKeyboardButton(text="Back", callback_data="back_likes")

    ikm2 = InlineKeyboardMarkup(
        inline_keyboard=[
            [btn1, btn2],
            [btn3],
        ]
    )
    return ikm2


def media():
    btn1 = InlineKeyboardButton(text="Instagram", url="https://www.instagram.com/muhammadalibussinesman/")
    btn2 = InlineKeyboardButton(text="Youtube", url="https://www.youtube.com/@next-u1k")
    btn3 = InlineKeyboardButton(text="Telegram", url="https://t.me/Muhammad_li")
    btn4 = InlineKeyboardButton(text="Back", callback_data="back_media")

    ikm3= InlineKeyboardMarkup(
        inline_keyboard=[
            [btn1, btn2, btn3],
            [btn4],
        ]
    )
    return ikm3


def teacher():
    btn1 = InlineKeyboardButton(text="Habibulloh Nuriddinov", callback_data="front")
    btn2 = InlineKeyboardButton(text="Shohruh Abdurahmon", callback_data="python")
    btn3 = InlineKeyboardButton(text="Back", callback_data="back_teacher")

    ikm4= InlineKeyboardMarkup(
        inline_keyboard=[
            [btn1, btn2],
            [btn3],
        ]
    )
    return ikm4
