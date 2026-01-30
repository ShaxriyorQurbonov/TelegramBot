from aiogram import Router, F
from aiogram.types import CallbackQuery

from keyboards.inline import main_menu, back_button
from texts.messages import (
    ABOUT_COURSE,MODULES_INFO, FAQ_INFO,
    PRICE_INFO, FREE_VIDEOS, CONTACT_INFO, MENU_MESSAGE
)

router = Router()
@router.callback_query(F.data == "about_course")
async def about_course(callback: CallbackQuery):
    await callback.message.edit_text(
        ABOUT_COURSE,
        reply_markup=main_menu(),
        parse_mode="HTML"
    )
    await callback.answer()


@router.callback_query(F.data == "price")
async def price_info(callback: CallbackQuery):
    await callback.message.edit_text(
        PRICE_INFO,
        reply_markup=main_menu(),
        parse_mode="HTML"
    )
    await callback.answer()

@router.callback_query(F.data == "modules")
async def modules_info(callback: CallbackQuery):
    await callback.message.edit_text(
        MODULES_INFO,
        reply_markup=main_menu(),
        parse_mode="HTML"
    )
    await callback.answer()


@router.callback_query(F.data == "faq")
async def faq_info(callback: CallbackQuery):
    await callback.message.edit_text(
        FAQ_INFO,
        reply_markup=main_menu(),
        parse_mode="HTML"
    )
    await callback.answer()


@router.callback_query(F.data == "free_videos")
async def free_videos(callback: CallbackQuery):
    await callback.message.edit_text(
        FREE_VIDEOS,
        reply_markup=main_menu(),
        parse_mode="HTML"
    )
    await callback.answer()

@router.callback_query(F.data == "contact")
async def contact_info(callback: CallbackQuery):
    await callback.message.edit_text(
        CONTACT_INFO,
        reply_markup=main_menu(),
        parse_mode="HTML"
    )
    await callback.answer()


@router.callback_query(F.data == "back_to_menu")
async def about_course(callback: CallbackQuery):
    await callback.message.edit_text(
        MENU_MESSAGE,
        reply_markup=main_menu(),
        parse_mode="HTML"
    )
    await callback.answer()
