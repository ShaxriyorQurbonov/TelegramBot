from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

def main_menu():
    """Asosiy menu tugmalari"""
    keyboard = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="📚  Kurs haqida", callback_data="about_course")],
        [InlineKeyboardButton(text="💰 Narx va Chegirma", callback_data="price")],
        [InlineKeyboardButton(text="📖 Kurs dasturi", callback_data="modules")],
        [InlineKeyboardButton(text="❓ Eng ko'p so'raladigan savollar", callback_data="faq")],
        [InlineKeyboardButton(text="📹 Bepul video darsliklar", callback_data="free_videos")],
        [InlineKeyboardButton(text="📞 Bog'lanish ", callback_data="contact")],
    ])
    return keyboard

def back_button():
    """Orqaga qaytish tugmasi"""
    keyboard = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="⬅️ Orqaga", callback_data="back_to_menu")],
    ])
    return keyboard