from config import *
# Start xabarlar
START_MESSAGES = """ 👋 <b> Assalomu aleykum !</b>

🎓 <b> UPLIFT INVEST !</b>ga xush kelibsiz!

🌟 Chet el kompaniyalarga halol investitsiya qilishni o'rganmoqchimisiz?

💼 Moliyaviy erkinlik sari yo'lingizni bizni kursimiz bilan boshlang!!!

Quyidagi tugmalardan birini tanlang 👇️ """

# Kurs haqida
ABOUT_COURSE = f"""📚 <b> Kurs haqida !</b>

Bu kurs siz uchun,  agar:

✅ Halol aksiyalarga investitsiya qilib boylik orttirishni xohlasangiz
✅ Oylik maoshga bog'lanmasdan passiv daromad istasangiz
✅ Moliyaviy savodxonligizini oshirmoqchi bo'lsangiz
✅ Pulingiz siz uchun xizmat qilishini xohlasangiz
✅ Moliyaviy erkinlikka erishmoqchi bo'lsangiz

🧑‍🏫 <b>Kurs Mualliflari !</b>
• Hondamir Nusratxo'jayev
• Javlon Otaqulov

📊 <b>Statistika !</b>

• 30+ soat videolar
• 450+ o'quvchilar
• 4.8 ⭐ reyting
• 7 ta katta modul 
• 9 ta qo'llanma
• 8 ta maxsus fayl

"""
# Narx va Chegirmalar
PRICE_INFO = f""""💰 <b> MAXSUS CHEGIRMA !</b> 

🔥 <b>Asl narx !</b> {ORIGINAL_PRICE}
💎 <b> Chegirma narx !</b> {DISCOUNT_PRICE}

🎁 <b>{DISCOUNT_PERCENT} CHEGIRMA - OYNI OXIRGACHA!</b>

  Bu yil davomida faqat bir marta taqdim etiladigan maxsus imkoniyat!
  
💡 <b> Bilimga sarmoya - eng foydali investitsiya !</b>

📝 Ro'yxatdan o'tish uchun:
🌐{WEBSITE}
📱{TELEGRAM_BOT}
☎️{PHONE}

"""

# Modullar
MODULES_INFO = """📖 <b>KURS O'QUV DASTURI</b>

🔓 <b>1-MODUL:</b> Aksiyalarga investitsiya qilish asoslari
• Investitsiya qilish bosqichlari
• Aksiya bozori va uning ishlash mexanizmi
• Moliyaviy ko'rsatkichlar

🔒 <b>2-MODUL:</b> Fundamental tahlil
• Kompaniyalarni baholash usullari
• Xavflarni kamaytirish

🔒 <b>3-MODUL:</b> Halol investitsiya
• Islomiy moliya tamoyillari
• AAOIFI standartlari
• Halol aksiyalarni tanlash

🔒 <b>4-MODUL:</b> Risk va psixologiya
• Riskni boshqarish strategiyalari
• Hissiyotlarni nazorat qilish

🔒 <b>5-MODUL:</b> Investitsiya strategiyalari
• Value investing
• Growth investing
• Dividend investing

🔒 <b>6-MODUL:</b> Broker va real investitsiya
• Interactive Brokers
• Hisob ochish
• Birinchi investitsiya

🔒 <b>7-MODUL:</b> Bonus va maxsus xizmatlar
• Halol aksiyalar ro'yxati
• Yopiq Telegram guruh
• Maxsus tavsiyalar"""

# FAQ
FAQ_INFO = f"""❓ <b>KO'P SO'RALADIGAN SAVOLLAR</b>

🔹 <b>Kurs muddati qancha?</b>
Kursni o'z vaqtingizda, o'z tezligingizda o'rganasiz. Umrbod kirish huquqi beriladi.

🔹 <b>Qancha pul bilan boshlash kerak?</b>
Minimal $100 dan boshlash mumkin, lekin $500-1000 tavsiya etiladi.

🔹 <b>Bo'lib to'lasa bo'ladimi?</b>
Ha, bo'lib to'lash imkoniyati mavjud. {TELEGRAM_BOT} orqali bog'laning.

🔹 <b>Amaliyot ham bo'ladimi?</b>
Ha! Real bozor sharoitida amaliy mashg'ulotlar bo'ladi.

🔹 <b>Kursni do'st bilan olsa bo'ladimi?</b>
Yo'q, kurs shaxsiy foydalanish uchun. Faqat yaqin oila a'zolari bilan ulashish mumkin.

🔹 <b>Kimlar uchun mo'ljallangan?</b>
18 yoshdan katta, investitsiyaga qiziquvchi har kim uchun. Oldindan bilim talab qilinmaydi.

📞 Boshqa savollar bo'lsa:
📱 {TELEGRAM_BOT}
☎️ {PHONE}"""

# Bepul videolar
FREE_VIDEOS = f""" 📹<b>BEPUL VIDEO DARSLIKLAR</b>

Sizga maxsus tayyorlangan bepul darsliklar:

🎥 <b>1. Investitsiya yoki Treyding?</b>
{VIDEO_TRADING_VS_INVESTING}

🎥 <b>2. Qancha daromad olish mumkin?</b>
{VIDEO_INCOME}

💡 Ushbu videolar orqali asosiy tushunchalarni o'zlashtiring va to'g'ri qaror qabul qiling!

🌐 Ko'proq bepul kontentlar uchun:
{WEBSITE} saytiga tashrif buyuring
 """
# Kontakt ma'lumotlari
CONTACT_INFO = f"""📞 <b> Biz bilan bog'lanish !</b>

Savollaringiz bo'lsa biz bilan bog'laning

📱 <b> Telegram !</b> {TELEGRAM_BOT}

📞 <b> Telefon !</b> {PHONE}

🌐 <b> Veb-sayt !</b> {WEBSITE}

⏰ <b> Ish vaqti: !</b>
Dushanba - Shanba: 9:00 - 18:00

💬 Sizning savollarinigzga tezda javob beramiz! 

"""

# Help xabari
HELP_MESSAGE = """📚 <b>YORDAM</b>

Botdan foydalanish juda oson!

Tugmalarni bosib, kerakli ma'lumotni oling:
• 📚 Kurs haqida to'liq ma'lumot
• 💰 Narx va chegirmalar
• 📖 O'quv dasturi
• ❓ Savollar-javoblar
• 📹 Bepul videolar
• 📞 Kontaktlar

/start - Asosiy menyuga qaytish"""

# Default javob
DEFAULT_MESSAGE = """👋 Assalomu alaykum!

Botdan foydalanish uchun /start buyrug'ini yuboring yoki quyidagi tugmalarni ishlating."""

# Menyu xabari
MENU_MESSAGE = """🎓 <b>UPLIFT INVEST</b>

Quyidagi bo'limlardan birini tanlang 👇"""
