import asyncio
import os
from dotenv import load_dotenv
from aiogram import Bot, Dispatcher, F
from aiogram.filters import CommandStart, StateFilter
from aiogram.types import Message, CallbackQuery
from aiogram.fsm.state import StatesGroup, State
from aiogram.fsm.context import FSMContext
from aiogram.fsm.storage.memory import MemoryStorage
from AD import keyboards2 as kb

load_dotenv()
BOT_TOKEN = os.getenv("BOT_TOKEN")

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher(storage=MemoryStorage())

class Form(StatesGroup):
    fio = State()
    vacancy = State()
    time = State()
    confirm = State()

@dp.message(CommandStart())
async def command_start(message: Message, state: FSMContext):
    await state.set_state(Form.fio)
    await message.answer("Введите ваше ФИО")

@dp.message(StateFilter(Form.fio))
async def step_one(message: Message, state: FSMContext):
    await state.update_data(fio=message.text)
    await state.set_state(Form.vacancy)
    await message.answer("На какую вакансию вы претендуете?")

@dp.message(StateFilter(Form.vacancy))
async def step_two(message: Message, state: FSMContext):
    await state.update_data(vacancy=message.text)
    await state.set_state(Form.time)
    await message.answer(
        "Выберите удобное время для собеседования:",
        reply_markup=kb.time_keyboard()
    )

@dp.callback_query(F.data.startswith("time_"), StateFilter(Form.time))
async def step_time(callback: CallbackQuery, state: FSMContext):
    chosen_time = callback.data.split("_")[1] + ":00"
    await state.update_data(time=chosen_time)
    await state.set_state(Form.confirm)

    data = await state.get_data()
    await callback.message.answer(
        f"Пожалуйста, проверьте данные перед отправкой:\n\n"
        f"👤 ФИО: {data['fio']}\n"
        f"💼 Вакансия: {data['vacancy']}\n"
        f"🕒 Время: {data['time']}\n\n"
        f"Подтвердите запись:",
        reply_markup=kb.confirm_keyboard()
    )
    await callback.answer()

@dp.callback_query(F.data.startswith("confirm_"), StateFilter(Form.confirm))
async def step_confirm(callback: CallbackQuery, state: FSMContext):
    data = await state.get_data()
    if callback.data == "confirm_yes":
        ADMIN_ID = 1500387128
        await bot.send_message(
            ADMIN_ID,
            f"📥 Новая заявка\n"
            f"👤 {data['fio']}\n"
            f"💼 Вакансия: {data['vacancy']}\n"
            f"🕒 Время: {data['time']}\n"
            f"🆔 Telegram: @{callback.from_user.username if callback.from_user.username else callback.from_user.id}"
        )
        await callback.message.answer("Спасибо! Ваша заявка отправлена 🙂", reply_markup=None)
    else:
        await callback.message.answer("Заявка отменена. Вы можете начать заново.", reply_markup=None)
    await state.clear()
    await callback.answer()

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
