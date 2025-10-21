from aiogram import Bot, Dispatcher, types, F
from inline_keyboard import menu, about, photo_ali, media, teacher
from aiogram.filters import Command
import asyncio
from aiogram.types import ReplyKeyboardRemove

API_TOKEN = "8124100928:AAGGd5CD-NWPjM1_USSYPnYXmgl6GK3AeZ0"
bot = Bot(token=API_TOKEN)
dp = Dispatcher()
photo_inline = 'https://optim.tildacdn.one/tild3839-6539-4133-a261-613836323530/-/resize/240x/-/format/webp/Sagdiyev.png.webp'
photo_front = 'https://optim.tildacdn.one/tild3033-6433-4936-b036-666335336638/-/resize/692x/-/format/webp/225.png.webp'
photo_python = 'https://optim.tildacdn.one/tild3130-3231-4439-a336-316532643238/-/resize/692x/-/format/webp/1.png.webp'
like = 0
dislike = 0


@dp.message(Command('start'))
async def start_message(message: types.Message):
    await message.answer(text='Assalomu aleykum bu men haqimdagi bot', reply_markup=menu())


@dp.message(F.text == '👤 About ME')
async def about_message(message: types.Message):
    await message.answer(text="Men haqimda ma'lumot", reply_markup=about())
    await message.answer(text="✅", reply_markup=ReplyKeyboardRemove())


@dp.callback_query(F.data == "Text")
async def about_text_message(callback: types.CallbackQuery):
    await callback.message.answer(text="Sagdiyev Muhammadali")


@dp.callback_query(F.data == "Photo")
async def about_photo_message(callback: types.CallbackQuery):
    await callback.message.delete()
    await callback.message.answer_photo(photo=photo_inline,
                                        reply_markup=photo_ali())


@dp.callback_query(F.data == "like")
async def like_message(callback: types.CallbackQuery):
    global like
    global dislike
    if dislike > 0:
        dislike = 0

    if like == 0:
        like += 1
        await callback.answer(text="Siz like bosdingiz")
    else:
        await callback.answer(text="Siz like ni qaytarib oldingiz",
                              show_alert=True)
        like = 0


@dp.callback_query(F.data == "dislike")
async def dislike_message(callback: types.CallbackQuery):
    global like
    global dislike
    if like > 0:
        like = 0

    if dislike == 0:
        dislike += 1
        await callback.answer(text="Siz dislike bosdingiz")
    else:
        await callback.answer(text="Siz dislike ni qaytarib oldingiz",
                              show_alert=True)
        dislike = 0


@dp.message(F.text == "🔗 Media URL")
async def media_message(message: types.Message):
    await message.answer(text="Media", reply_markup=media())


@dp.message(F.text == "👨‍🏫 My teacher")
async def media_message(message: types.Message):
    await message.answer(text="Meni oilam", reply_markup=teacher())


@dp.callback_query(F.data == "front")
async def front_photo_message(callback: types.CallbackQuery):
    await callback.message.delete()
    await callback.message.answer_photo(photo=photo_front,
                                        caption="Bu meni 'Frontend' ustozim bo'lib, bular bizga frontend ya'ni "
                                                "web saytni skelet qismi o'rgatardilar.",
                                        reply_markup=teacher())


@dp.callback_query(F.data == "python")
async def front_photo_message(callback: types.CallbackQuery):
    await callback.message.delete()
    await callback.message.answer_photo(photo=photo_python,
                                        caption="Bu meni 'Python' ustozim bo'lib, bular bizga python ya'ni "
                                                "web saytni tashqi qismini o'rgatadila.",
                                        reply_markup=teacher())


@dp.callback_query(F.data == "back_teacher")
async def back_family_message(callback: types.CallbackQuery):
    await callback.answer()
    await callback.message.delete()
    await callback.message.answer("Asosiy menu", reply_markup=menu())


@dp.callback_query(F.data == "back_media")
async def back_media_message(callback: types.CallbackQuery):
    await callback.answer()
    await callback.message.delete()
    await callback.message.answer("Asosiy menu", reply_markup=menu())


@dp.callback_query(F.data == "back_about")
async def back_about_message(callback: types.CallbackQuery):
    await callback.answer()
    await callback.message.delete()
    await callback.message.answer("Asosiy menu", reply_markup=menu())


@dp.callback_query(F.data == "back_likes")
async def back_likes_message(callback: types.CallbackQuery):
    await callback.answer()
    await callback.message.delete()
    await callback.message.answer("Ortga", reply_markup=about())


async def main():
    await dp.start_polling(bot)


if __name__ == '__main__':
    asyncio.run(main())

