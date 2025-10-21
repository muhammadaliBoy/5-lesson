from aiogram import Bot, Dispatcher, types, F
from inline_keyboard import menu
from aiogram.filters import Command
import asyncio
from aiogram.types import KeyboardButton

API_TOKEN = "7513197323:AAGEfScivax4zlXSviQkJuZyvopeg02ajmA"
bot = Bot(token=API_TOKEN)
dp = Dispatcher()
photos = [
    'https://www.bmwgroup.com/en/_jcr_content/main/layoutcontainer_copy/columncontrol/columncontrolparsys/teasertextimage_0_co_2062421222.coreimg.jpeg/1741614666988/the-new-bmw-i5-edrive-720x720.jpeg',
    'https://www.usnews.com/object/image/00000195-cd4f-d6dc-a9ff-cf6feec90000/usnpx-2024mercedesamggt-angularfront-zd.jpg?update-time=1742906322426&size=responsive640&format=webp',
    'https://mediaservice.audi.com/media/fast/v3_x2STYhbZRiFvzxjZqb57c3MZOZmYqK5uVGUdJJM0tbWKKmCVloIzliQocRvku8mGfPXm5sxokIRdNGNC9FWN4pIXVjF1k2pdlFaRFE3YkFEQaqIQi0F6w-IP3fcvbzvec85cM6pX4R3ZAvW9p36df7PyenV7xBiPBBi4m7hdUb2et8jhKjia3dlUy1tDFRz_k7l2P1eVo2drNwcLBVyhVL2_9UDq9lqJVt5pJQfZ4sP5bOy0wl7Jpud_rrsTLk0nmlx7PDFfxMn1t6v3Jh6Zt_sj970i1IXE0JMHRXC-_qWlgjNjOzOQNqyu8NWw0G_N2xvKu12a1e9kGtY-WVLSVmsNxrWrlLOaqwXVa6R31koyeWiskqWFXEpjosJV1vM9pr1uuUac5aLDTV83OkPxh0xae0e2Lsb4qYt49x6mJvXiK4QPU30LHoQ_R9iJ4mdJfk2yQ9IfkryC1KXSf2O4cHwY9yP8SjGdTI6mXvJPInYT2BM4DXCt7BwmsUfiPeIP0b8WeIOyb2YNxBFtPNENOZeJbpEbIP0HaS_xpzDPIT5Hj4_vjcJ7CBwD0GHkIs_SGSDyDnmvkTvoH-Gfh1jmnSY9Drpk6TfwdyLfz_-34i-RfATtABaDU2hXSJyBH2EfpH4wyS-JfEHib9IbiO5naRB6hrGyxgOxocYF0j_jDmDeRtmFfMKwRMEv2H7GWJPYexhYUTsHOGvmP2IuRbRY0QvMH-NhedIHsVcwzyC-Tliim3f4zuAbwP_TvwS_9P4PyYQIPAuwT7BFwheJhQiXCFyEP04sSssRoifIXGe5B5Sf2Ok0B5EX0V_nrgX4ycCi4SuEr6K5kF7Be0NopfclF9Svc22m25X9ZzyfW5PHNlz2rK20h85rYplt-sy80S74bTK-bsKuUxLtZstp5wvFnMZ2Rm0ZNmxRypTl11ly_KK4_a7VqkVarmce--5fXfaLme52h-2t6YDW9-ZoaOU3e41Za_ZUeV8LtNVjmxIR24qe-iiyoWZicqh6n84kCJIVwMAAA.webp?wid=591'
]
photo = 'https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcRtNey6gXpK051jvKfN1E16iiXdZZE1LAyuNw&s'


@dp.message(Command('start'))
async def start_message(message: types.Message):
    await message.answer(text='Assalomu aleykum bizning botimizga xush kelibsiz!', reply_markup=menu())


@dp.message(F.text == "📍 Filiallar")
async def fil_message(message: types.Message):
    await message.answer('Filiallar bolimiga otdingiz', reply_markup=fil())


@dp.message(F.text == "⬅️ Ortga")
async def fil_message(message: types.Message):
    await message.answer('Asosiy menyu', reply_markup=menu())


@dp.message(F.text == "🇺🇿/🇷🇺 Til")
async def fil_message(message: types.Message):
    await message.answer('Til menyusi', reply_markup=til())


@dp.message(F.text == 'about')
async def about_message(message: types.Message):
    await message.answer('Man haqimda.Man 11 yoshman ismim Muhammadali familam Sagdiyev man PDP Juniorda oqiyman.'
                         'Sizlarga ham tavsiya qilaman')


@dp.message(F.text == 'photo')
async def photo_message(message: types.Message):
    await message.answer_photo(photo=photo)


@dp.message(F.text == 'photos')
async def photos_message(message: types.Message):
    await message.answer_photo(photo=photos[0])
    await message.answer_photo(photo=photos[1])
    await message.answer_photo(photo=photos[2])

async def main():
    await dp.start_polling(bot)


if __name__ == '__main__':
    asyncio.run(main())
