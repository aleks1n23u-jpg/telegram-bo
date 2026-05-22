import asyncio
import os
import random

from aiogram import Bot, Dispatcher, F
from aiogram.types import Message, CallbackQuery, FSInputFile
from aiogram.utils.keyboard import InlineKeyboardBuilder
from aiogram.fsm.storage.memory import MemoryStorage

TOKEN = "8907089563:AAExMo9eYgVFg1q1odhzlNXWoQkCtrk-6X8"

bot = Bot(token=TOKEN)
dp = Dispatcher(storage=MemoryStorage())

BASE_DIR = os.path.dirname(os.path.abspath(__file__))


def photo(num: int):
    return FSInputFile(os.path.join(BASE_DIR, "images", f"{num}.jpg"))


# ---------------------------
# КВЕСТ (15 ЭКРАНОВ)
# ---------------------------
slides = [

    # 1
    {
        "photo": 1,
        "text": "👋 Добро пожаловать в квест «Код города»!",
        "type": "next",
        "btn": "Далее"
    },

    # 2
    {
        "photo": 2,
        "text": "Слоним — один из древнейших городов Беларуси...",
        "type": "next",
        "btn": "Начать квест"
    },

    # 3
    {
        "photo": 3,
        "text": "В нашем городе есть улицы, которые носят имена этих поэтов-друзей",
        "type": "quiz",
        "answers": [
            "Пушкин и Мицкевич",
            "Купала и Колас",
            "Лермонтов и Тургенев",
            "Есенин и Блок"
        ],
        "correct": "Пушкин и Мицкевич"
    },

    # 4
    {
        "photo": 4,
        "text": "Часовня при въезде в город в 1745 году",
        "type": "quiz",
        "answers": [
            "ул. Ленина и Советская",
            "ул. Пушкина и ул. А. Мицкевича",
            "ул. Победы и Октябрьская",
            "ул. Гагарина и Брестская"
        ],
        "correct": "ул. Пушкина и ул. А. Мицкевича"
    },

    # 5
    {
        "photo": 5,
        "text": "К улице великого писателя прилегают улицы классиков русской литературы",
        "type": "quiz",
        "answers": [
            "А. Чехов и Н. Гоголь",
            "М. Ю. Лермонтов и И. С. Тургенев",
            "И. Бунин и Куприн",
            "Ф. Достоевский и Толстой"
        ],
        "correct": "М. Ю. Лермонтов и И. С. Тургенев"
    },

    # 6
    {
        "photo": 6,
        "text": "Мацей Бурачок — псевдоним писателя. Найдите улицу",
        "type": "quiz",
        "answers": [
            "Ф. Богушевич",
            "Я. Колас",
            "М. Богданович",
            "К. Калиновский"
        ],
        "correct": "Ф. Богушевич"
    },

    # 7
    {
        "photo": 7,
        "text": "Соотнесите объекты (пример: 1а2б3в) а) Водонапорная башня б) Редакция газеты в) Пожарная колонка г) Спасо-Преображенский собор д) Школа искусств е) Налоговая инспекция",
        "type": "quiz",
        "answers": [
            "1е2г3д4б5а6в",
            "1а2б3в4г5д6е",
            "1в2г3д4е5а6б",
            "1б2в3г4д5е6а"
        ],
        "correct": "1е2г3д4б5а6в"
    },

    # 8
    {
        "photo": 8,
        "text": "Улица с гостиницей «Московская»",
        "type": "quiz",
        "answers": [
            "ул. Я. Купалы",
            "ул. Ленина",
            "ул. Советская",
            "ул. Горького"
        ],
        "correct": "ул. Я. Купалы"
    },

    # 9
    {
        "photo": 9,
        "text": "Бывшая Путейная улица",
        "type": "quiz",
        "answers": [
            "ул. В. Маяковского",
            "ул. Пушкина",
            "ул. Есенина",
            "ул. Горького"
        ],
        "correct": "ул. В. Маяковского"
    },

    # 10
    {
        "photo": 10,
        "text": "Парадная → Мицкевича → ?",
        "type": "quiz",
        "answers": [
            "ул. Первомайская",
            "ул. Советская",
            "ул. Октябрьская",
            "ул. Победы"
        ],
        "correct": "ул. Первомайская"
    },

    # 11
    {
        "photo": 11,
        "text": "Настоящая фамилия классика",
        "type": "quiz",
        "answers": [
            "К. Мицкевич",
            "Я. Купала",
            "Ф. Богушевич",
            "Я. Колас"
        ],
        "correct": "К. Мицкевич"
    },

    # 12
    {
        "photo": 12,
        "text": "Поэт из Слонима",
        "type": "quiz",
        "answers": [
            "О. Лойко",
            "М. Танк",
            "П. Бровка",
            "В. Быков"
        ],
        "correct": "О. Лойко"
    },

    # 13
    {
        "photo": 13,
        "text": "Узнай авторов (пример: 1а2б3в) а) Лермонтов б) Пушкин в) Маяковский г) Тургенев д) Я. Колас е) Я. Купала ж) Ф. Богушевичь",
        "type": "quiz",
        "answers": [
            "1б2в3а4г5е6д7ж",
            "1а2б3в4г5д6е7ж",
            "1в2г3д4е5ж6а7б",
            "1г2д3е4ж5а6б7в"
        ],
        "correct": "1б2в3а4г5е6д7ж"
    },

    # 14
    {
        "photo": 14,
        "text": "Финальный этап",
        "type": "next",
        "btn": "Далее"
    },

    # 15
    {
        "photo": 15,
        "text": "🎉 Поздравляем! Квест пройден!",
        "type": "end"
    }
]


# ---------------------------
# ОТПРАВКА СЛАЙДА
# ---------------------------
async def send_slide(chat_id, index: int):
    slide = slides[index]

    kb = InlineKeyboardBuilder()

    if slide["type"] == "next":
        kb.button(text=slide["btn"], callback_data=f"next_{index}")

    elif slide["type"] == "quiz":
        answers = slide["answers"].copy()
        random.shuffle(answers)

        for a in answers:
            kb.button(text=a, callback_data=f"ans_{index}_{a}")

    kb.adjust(1)

    await bot.send_photo(
        chat_id,
        photo(index + 1),
        caption=slide["text"],
        reply_markup=kb.as_markup()
    )


# ---------------------------
# START
# ---------------------------
@dp.message(F.text == "/start")
async def start(message: Message):
    await message.answer("🚀 Квест «Код города» начат!")
    await send_slide(message.chat.id, 0)


# ---------------------------
# NEXT
# ---------------------------
@dp.callback_query(F.data.startswith("next_"))
async def next_slide(callback: CallbackQuery):
    index = int(callback.data.split("_")[1])

    await callback.answer()
    await send_slide(callback.message.chat.id, index + 1)


# ---------------------------
# QUIZ
# ---------------------------
@dp.callback_query(F.data.startswith("ans_"))
async def quiz(callback: CallbackQuery):
    _, index, answer = callback.data.split("_")
    index = int(index)

    slide = slides[index]

    await callback.answer()

    if answer == slide["correct"]:
        await callback.message.answer("✅ Верно!")
        await send_slide(callback.message.chat.id, index + 1)
    else:
        await callback.message.answer("❌ Неверно")
async def main():
    await bot.delete_webhook(drop_pending_updates=True)
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())