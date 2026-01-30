from aiogram import Router
from aiogram.enums import ParseMode
from aiogram.filters import CommandStart, Command
from aiogram.types import Message

from keyboards.inline import main_menu
from texts.messages import START_MESSAGES,HELP_MESSAGE,DEFAULT_MESSAGE

router = Router()

@router.message(CommandStart())
async def start_message(message: Message):
    await message.answer(
        START_MESSAGES,
        reply_markup=main_menu(),
        parse_mode=ParseMode.HTML,
    )

@router.message(Command("help"))
async def cmd_help(message: Message):
    await message.answer(
        HELP_MESSAGE,
        parse_mode=ParseMode.HTML,
    )

@router.message()
async def echo_message(message: Message):
    await message.answer(
        DEFAULT_MESSAGE,
        reply_markup=main_menu(),
    )