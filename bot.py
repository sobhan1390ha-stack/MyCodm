# bot.py
import logging
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, ContextTypes

from data import GUNS, PERKS, TIPS, SETTINGS, QUIZ_QUESTIONS, BASE_URL

# ==================== توکن ====================
# ⚠️ توکن رباتت رو اینجا جایگزین کن
BOT_TOKEN = "9132475845:AAEncU0oNAc5zrVovMzSA9VXKfaJSSwKCL8"

# ==================== لاگ ====================
logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO
)
logger = logging.getLogger(__name__)

# ==================== منوی اصلی ====================

def main_menu_keyboard():
    keyboard = [
        [InlineKeyboardButton("🔫 اسلحه‌ها (Guns)", callback_data="menu_guns")],
        [InlineKeyboardButton("🟢🔴🔵 پرک‌ها (Perks)", callback_data="menu_perks")],
        [InlineKeyboardButton("💡 ترفندها (Tips)", callback_data="menu_tips")],
        [InlineKeyboardButton("⚙️ تنظیمات (Settings)", callback_data="menu_settings")],
        [InlineKeyboardButton("🎯 مینی‌گیم", callback_data="menu_game")],
    ]
    return InlineKeyboardMarkup(keyboard)


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = (
        "🎮 **به ربات MyCodm خوش آمدی!**\n\n"
        "اینجا می‌تونی:\n"
        "🔫 لوداوت و اتچمنت‌های اسلحه‌های AR رو ببینی\n"
        "🟢🔴🔵 پرک‌های مولتی‌پلیر رو یاد بگیری\n"
        "💡 ترفندهای بازی رو بخونی\n"
        "⚙️ تنظیمات کامل رو یاد بگیری\n"
        "🎯 توی مینی‌گیم شرکت کنی\n\n"
        "یکی از گزینه‌ها رو انتخاب کن:"
    )
    await update.message.reply_text(
        text,
        reply_markup=main_menu_keyboard(),
        parse_mode="Markdown"
    )


# ==================== منوی اسلحه‌ها ====================

def guns_menu_keyboard():
    gun_names = list(GUNS.keys())
    keyboard = []
    for i in range(0, len(gun_names), 2):
        row = [InlineKeyboardButton(gun_names[i], callback_data=f"gun_{gun_names[i]}")]
        if i + 1 < len(gun_names):
            row.append(InlineKeyboardButton(gun_names[i + 1], callback_data=f"gun_{gun_names[i + 1]}"))
        keyboard.append(row)
    keyboard.append([InlineKeyboardButton("🔙 بازگشت", callback_data="main_menu")])
    return InlineKeyboardMarkup(keyboard)


async def show_guns_menu(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    await query.edit_message_text(
        "🔫 **یکی از اسلحه‌ها رو انتخاب کن:**",
        reply_markup=guns_menu_keyboard(),
        parse_mode="Markdown"
    )


async def show_gun_detail(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    gun_name = query.data.replace("gun_", "")
    gun = GUNS.get(gun_name)

    if not gun:
        await query.message.reply_text("❌ اسلحه پیدا نشد!")
        return

    attachments_text = f"🔫 **{gun_name}**\n\n🔧 **اتچمنت‌های پیشنهادی:**\n"
    for i, att in enumerate(gun["attachments"], 1):
        attachments_text += f"{i}. {att}\n"

    image_url = BASE_URL + gun["file"]

    try:
        await query.message.reply_photo(
            photo=image_url,
            caption=attachments_text,
            parse_mode="Markdown"
        )
    except Exception as e:
        logger.error(f"خطا در ارسال عکس {image_url}: {e}")
        await query.message.reply_text(attachments_text, parse_mode="Markdown")

    keyboard = [[InlineKeyboardButton("🔙 بازگشت به لیست", callback_data="menu_guns")]]
    await query.message.reply_text(
        "می‌خوای اسلحه دیگه‌ای ببینی؟",
        reply_markup=InlineKeyboardMarkup(keyboard)
    )


# ==================== پرک‌ها ====================

def perks_menu_keyboard():
    keyboard = [[InlineKeyboardButton(key, callback_data=f"perk_{key}")] for key in PERKS.keys()]
    keyboard.append([InlineKeyboardButton("🔙 بازگشت", callback_data="main_menu")])
    return InlineKeyboardMarkup(keyboard)


async def show_perks_menu(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    await query.edit_message_text(
        "🟢🔴🔵 **دسته پرک رو انتخاب کن:**",
        reply_markup=perks_menu_keyboard(),
        parse_mode="Markdown"
    )


async def show_perk_detail(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    perk_key = query.data.replace("perk_", "")
    perk_text = PERKS.get(perk_key, "❌ پیدا نشد")

    keyboard = [[InlineKeyboardButton("🔙 بازگشت", callback_data="menu_perks")]]
    await query.edit_message_text(
        perk_text,
        reply_markup=InlineKeyboardMarkup(keyboard),
        parse_mode="Markdown"
    )


# ==================== ترفندها ====================

async def show_tips(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    text = "💡 **ترفندهای کالاف دیوتی موبایل:**\n\n"
    for i, tip in enumerate(TIPS, 1):
        text += f"{i}. {tip}\n\n"

    keyboard = [[InlineKeyboardButton("🔙 بازگشت", callback_data="main_menu")]]
    await query.edit_message_text(
        text,
        reply_markup=InlineKeyboardMarkup(keyboard),
        parse_mode="Markdown"
    )


# ==================== تنظیمات ====================

def settings_menu_keyboard():
    setting_keys = list(SETTINGS.keys())
    keyboard = []
    for i in range(0, len(setting_keys), 2):
        row = [InlineKeyboardButton(setting_keys[i], callback_data=f"setting_{setting_keys[i]}")]
        if i + 1 < len(setting_keys):
            row.append(InlineKeyboardButton(setting_keys[i + 1], callback_data=f"setting_{setting_keys[i + 1]}"))
        keyboard.append(row)
    keyboard.append([InlineKeyboardButton("🔙 بازگشت", callback_data="main_menu")])
    return InlineKeyboardMarkup(keyboard)


async def show_settings_menu(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    await query.edit_message_text(
        "⚙️ **یکی از تنظیمات رو انتخاب کن:**",
        reply_markup=settings_menu_keyboard(),
        parse_mode="Markdown"
    )


async def show_setting_detail(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    setting_key = query.data.replace("setting_", "")
    setting_text = SETTINGS.get(setting_key, "❌ پیدا نشد")

    keyboard = [[InlineKeyboardButton("🔙 بازگشت", callback_data="menu_settings")]]
    await query.edit_message_text(
        f"⚙️ {setting_text}",
        reply_markup=InlineKeyboardMarkup(keyboard),
        parse_mode="Markdown"
    )


# ==================== مینی‌گیم ====================

def game_menu_keyboard():
    keyboard = [
        [InlineKeyboardButton("🎯 شروع کوییز", callback_data="game_start")],
        [InlineKeyboardButton("🔙 بازگشت", callback_data="main_menu")],
    ]
    return InlineKeyboardMarkup(keyboard)


async def show_game_menu(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    await query.edit_message_text(
        "🎯 **مینی‌گیم کالاف دیوتی موبایل**\n\n"
        "دانش خودت رو درباره کالاف دیوتی موبایل محک بزن!\n"
        "روی «شروع کوییز» بزن.",
        reply_markup=game_menu_keyboard(),
        parse_mode="Markdown"
    )


async def start_quiz(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    context.user_data["quiz_index"] = 0
    context.user_data["quiz_score"] = 0
    await send_question(update, context, edit=True)


async def send_question(update: Update, context: ContextTypes.DEFAULT_TYPE, edit=False):
    query = update.callback_query
    idx = context.user_data.get("quiz_index", 0)

    if idx >= len(QUIZ_QUESTIONS):
        score = context.user_data.get("quiz_score", 0)
        total = len(QUIZ_QUESTIONS)
        text = (
            f"🎉 **کوییز تموم شد!**\n\n"
            f"امتیاز تو: **{score}** از **{total}**\n\n"
        )
        if score == total:
            text += "🏆 عالی! تو یه حرفه‌ای واقعی هستی!"
        elif score >= total // 2:
            text += "👍 خوب بود! یه کم دیگه تمرین کن."
        else:
            text += "📚 نیاز به تمرین بیشتر داری!"

        keyboard = [[InlineKeyboardButton("🔙 بازگشت به منو", callback_data="main_menu")]]
        if edit:
            await query.edit_message_text(text, reply_markup=InlineKeyboardMarkup(keyboard), parse_mode="Markdown")
        else:
            await query.message.reply_text(text, reply_markup=InlineKeyboardMarkup(keyboard), parse_mode="Markdown")
        return

    q = QUIZ_QUESTIONS[idx]
    text = f"❓ **سوال {idx + 1}/{len(QUIZ_QUESTIONS)}**\n\n{q['question']}"

    keyboard = [[InlineKeyboardButton(opt, callback_data=f"quiz_answer_{opt}")] for opt in q["options"]]

    if edit:
        await query.edit_message_text(text, reply_markup=InlineKeyboardMarkup(keyboard), parse_mode="Markdown")
    else:
        await query.message.reply_text(text, reply_markup=InlineKeyboardMarkup(keyboard), parse_mode="Markdown")


async def answer_quiz(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    answer = query.data.replace("quiz_answer_", "")
    idx = context.user_data.get("quiz_index", 0)
    q = QUIZ_QUESTIONS[idx]

    if answer == q["answer"]:
        context.user_data["quiz_score"] = context.user_data.get("quiz_score", 0) + 1
        await query.message.reply_text("✅ درست بود! 🎉")
    else:
        await query.message.reply_text(f"❌ غلط بود! جواب درست: **{q['answer']}**", parse_mode="Markdown")

    context.user_data["quiz_index"] = idx + 1
    await send_question(update, context, edit=False)


# ==================== روتر کلی ====================

async def button_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    data = query.data

    if data == "main_menu":
        await query.answer()
        await query.edit_message_text(
            "🎮 **منوی اصلی MyCodm:**\n\nیکی از گزینه‌ها رو انتخاب کن:",
            reply_markup=main_menu_keyboard(),
            parse_mode="Markdown"
        )
    elif data == "menu_guns":
        await show_guns_menu(update, context)
    elif data.startswith("gun_"):
        await show_gun_detail(update, context)
    elif data == "menu_perks":
        await show_perks_menu(update, context)
    elif data.startswith("perk_"):
        await show_perk_detail(update, context)
    elif data == "menu_tips":
        await show_tips(update, context)
    elif data == "menu_settings":
        await show_settings_menu(update, context)
    elif data.startswith("setting_"):
        await show_setting_detail(update, context)
    elif data == "menu_game":
        await show_game_menu(update, context)
    elif data == "game_start":
        await start_quiz(update, context)
    elif data.startswith("quiz_answer_"):
        await answer_quiz(update, context)


# ==================== اجرا ====================

def main():
    app = Application.builder().token(BOT_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(button_handler))

    logger.info("ربات شروع به کار کرد...")
    app.run_polling()


if __name__ == "__main__":
    main()
