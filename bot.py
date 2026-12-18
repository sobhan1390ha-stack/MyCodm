import logging
import threading
import os
from flask import Flask
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, ContextTypes
from data import GUNS, PERKS, TRICKS, RANKS, CATEGORIES_KEYS
from minigame import QUESTIONS
from settings import SETTINGS_MENU
from maps import MAPS

logging.basicConfig(level=logging.INFO)
TOKEN = os.environ.get("TOKEN", "9132475845:AAEncU0oNAc5zrVovMzSA9VXKfaJSSwKCL8")

CAT_BUTTONS = {
    "ar": "🔫 تهاجمی | Assault Rifle",
    "smg": "🔫 SMG | سبک",
    "lmg": "🧨 مسلسل سنگین | LMG",
    "snipe": "🎯 تک‌تیرانداز | Sniper",
    "Shoutgun": "💥 شاتگان | Shotgun",
    "Marksman": "🏹 مارک‌من | Marksman",
    "pistol": "🔫 کلت | Pistol"
}

CAT_GUNS = {
    "ar": ["ak47","m4","ak117","bk57","lk24","asm10","type25","manowar","hbra3","kn44","drh","asval","cr56","m13","swordfish","kilo141","oden","krig6","maddox","grau556","ffar1","groza","bp50","type19","fr556","m16","icr1","hvk30","bal27","lachmann556","peacekeeper","em2","lag53","ram7","vargos","cronen","isohemlock","xm4","grav"],
    "smg": ["rus79u","chicom","msmc","razorback","pdw57","pharo","gks","hg40","cordite","qq9","fennec","agr556","qxr","pp19","mx9","cbr4","ppsh41","ksp45","switchblade","lapa","ots9","cx9","striker45","tec9","vmp","uss9","sten","mac10","lc10","iso","fsshurricane","statichv"],
    "lmg": ["s36","ul736","m4lmg","chopper","holger26","hades","pkm","dingo","bruen","rpd","mg42","dp27","mg82","raal"],
    "snipe": ["dlq33","arctic50","m21ebr","xpr50","outlaw","locus","svd","zrg20mm","rytec","hdr","koshka","lw3","line3","na45","signal50"],
    "Shoutgun": ["by15","hs0405","hs2126","striker","krm","echo","r90","jak12","argus","vlkrogue","einhorn"],
    "Marksman": ["kilobolt","mk2","spr208","sks","so14","m1garand","type63"],
    "pistol": ["mw11","j358","50gs","renetti","shorty","lcar9","dobvra","crossbow","machinepistol"]
}

async def main_menu(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = "🎮 به ربات MyCodm خوش آمدید!\n🎮 Welcome to MyCodm Bot!\n\nیک گزینه را انتخاب کنید / Choose an option:"
    buttons = [
        [InlineKeyboardButton("🔫 اسلحه‌ها | Guns", callback_data="menu_guns")],
        [InlineKeyboardButton("🧩 پرک‌ها | Perks", callback_data="menu_perks")],
        [InlineKeyboardButton("💡 ترفندها | Tricks", callback_data="menu_tricks")],
        [InlineKeyboardButton("⚙️ تنظیمات | Settings", callback_data="menu_settings")],
        [InlineKeyboardButton("🎮 مینی‌گیم | Minigame", callback_data="menu_minigame")],
        [InlineKeyboardButton("🏅 رنک و مدال | Ranks & Medals", callback_data="menu_ranks")],
        [InlineKeyboardButton("🗺 نقشه‌ها | Maps", callback_data="menu_maps")]
    ]
    if update.callback_query:
        await update.callback_query.edit_message_text(text, reply_markup=InlineKeyboardMarkup(buttons))
    else:
        await update.message.reply_text(text, reply_markup=InlineKeyboardMarkup(buttons))

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await main_menu(update, context)

async def button_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    data = query.data

    # ===== Guns Menu =====
    if data == "menu_guns":
        buttons = [[InlineKeyboardButton(CAT_BUTTONS[c], callback_data=f"cat_{c}")] for c in CATEGORIES_KEYS]
        buttons.append([InlineKeyboardButton("🔙 بازگشت | Back", callback_data="back_main")])
        await query.edit_message_text("🔫 دسته اسلحه را انتخاب کنید:\n🔫 Select weapon category:", reply_markup=InlineKeyboardMarkup(buttons))
        return

    if data.startswith("cat_"):
        cat = data.split("_", 1)[1]
        keys = CAT_GUNS.get(cat, [])
        buttons = [[InlineKeyboardButton(GUNS[k]["name"], callback_data=f"gun_{k}")] for k in keys]
        buttons.append([InlineKeyboardButton("🔙 بازگشت | Back", callback_data="menu_guns")])
        await query.edit_message_text("🔫 یک اسلحه انتخاب کنید:\n🔫 Select a gun:", reply_markup=InlineKeyboardMarkup(buttons))
        return

    if data.startswith("gun_"):
        key = data.split("_", 1)[1]
        gun = GUNS.get(key)
        if gun:
            att = gun["attachment"]
            caption = f"🔫 {gun['name']}\n\n🛠 {att['name']}"
            try:
                with open(att["img"], "rb") as photo:
                    await query.message.reply_photo(photo=photo, caption=caption)
            except FileNotFoundError:
                await query.message.reply_text(caption + "\n(⚠️ تصویر یافت نشد | Image not found)")
        return

    # ===== Perks =====
    if data == "menu_perks":
        buttons = [
            [InlineKeyboardButton("🟢 سبز | Green", callback_data="perk_green")],
            [InlineKeyboardButton("🔴 قرمز | Red", callback_data="perk_red")],
            [InlineKeyboardButton("🔵 آبی | Blue", callback_data="perk_blue")],
            [InlineKeyboardButton("🔙 بازگشت | Back", callback_data="back_main")]
        ]
        await query.edit_message_text("🧩 دسته پرک را انتخاب کنید:\n🧩 Select perk category:", reply_markup=InlineKeyboardMarkup(buttons))
        return

    if data.startswith("perk_"):
        p = data.split("_", 1)[1]
        buttons = [[InlineKeyboardButton("🔙 بازگشت | Back", callback_data="menu_perks")]]
        await query.edit_message_text(PERKS[p], reply_markup=InlineKeyboardMarkup(buttons))
        return

    # ===== Tricks =====
    if data == "menu_tricks":
        buttons = [[InlineKeyboardButton("🔙 بازگشت | Back", callback_data="back_main")]]
        await query.edit_message_text(TRICKS, reply_markup=InlineKeyboardMarkup(buttons))
        return

    # ===== Settings =====
    if data == "menu_settings":
        buttons = [
            [InlineKeyboardButton("🎮 مولتی‌پلیر | Multiplayer", callback_data="set_menu_mp")],
            [InlineKeyboardButton("🪂 بتل رویال | Battle Royale", callback_data="set_menu_br")],
            [InlineKeyboardButton("🔙 بازگشت | Back", callback_data="back_main")]
        ]
        await query.edit_message_text("⚙️ بخش تنظیمات را انتخاب کنید:\n⚙️ Select settings section:", reply_markup=InlineKeyboardMarkup(buttons))
        return

    if data in ("set_menu_mp", "set_menu_br"):
        section = data.split("_")[-1]
        menu = SETTINGS_MENU[section]
        # صفحه‌بندی: هر صفحه ۱۰ دکمه
        page = context.user_data.get("set_page", 0)
        items = list(menu["items"].items())
        per_page = 10
        start_idx = page * per_page
        end_idx = start_idx + per_page
        page_items = items[start_idx:end_idx]
        buttons = [[InlineKeyboardButton(v[0], callback_data=f"setting_{k}")] for k, v in page_items]
        nav = []
        if page > 0:
            nav.append(InlineKeyboardButton("⬅️ قبلی | Prev", callback_data=f"setpage_{section}_{page-1}"))
        if end_idx < len(items):
            nav.append(InlineKeyboardButton("بعدی | Next ➡️", callback_data=f"setpage_{section}_{page+1}"))
        if nav:
            buttons.append(nav)
        buttons.append([InlineKeyboardButton("🔙 بازگشت | Back", callback_data="menu_settings")])
        await query.edit_message_text(f"{menu['title']}\n\nصفحه {page+1}:", reply_markup=InlineKeyboardMarkup(buttons))
        return

    if data.startswith("setpage_"):
        parts = data.split("_")
        section = parts[1]
        page = int(parts[2])
        context.user_data["set_page"] = page
        # دوباره منوی همون بخش رو باز کن
        menu = SETTINGS_MENU[section]
        items = list(menu["items"].items())
        per_page = 10
        start_idx = page * per_page
        end_idx = start_idx + per_page
        page_items = items[start_idx:end_idx]
        buttons = [[InlineKeyboardButton(v[0], callback_data=f"setting_{k}")] for k, v in page_items]
        nav = []
        if page > 0:
            nav.append(InlineKeyboardButton("⬅️ قبلی | Prev", callback_data=f"setpage_{section}_{page-1}"))
        if end_idx < len(items):
            nav.append(InlineKeyboardButton("بعدی | Next ➡️", callback_data=f"setpage_{section}_{page+1}"))
        if nav:
            buttons.append(nav)
        buttons.append([InlineKeyboardButton("🔙 بازگشت | Back", callback_data="menu_settings")])
        await query.edit_message_text(f"{menu['title']}\n\nصفحه {page+1}:", reply_markup=InlineKeyboardMarkup(buttons))
        return

    if data.startswith("setting_"):
        key = data.replace("setting_", "")
        text = "توضیحی موجود نیست | No description"
        for sec in SETTINGS_MENU.values():
            if key in sec["items"]:
                text = sec["items"][key][1]
                break
        buttons = [[InlineKeyboardButton("🔙 بازگشت | Back", callback_data="menu_settings")]]
        await query.edit_message_text(text, reply_markup=InlineKeyboardMarkup(buttons))
        return

    # ===== Minigame =====
    if data == "menu_minigame":
        context.user_data["mg_index"] = 0
        context.user_data["mg_score"] = 0
        await show_question(update, context)
        return

    if data.startswith("mg_ans_"):
        idx = context.user_data.get("mg_index", 0)
        ans = data.replace("mg_ans_", "")
        correct = QUESTIONS[idx]["answer"]
        if ans == correct:
            context.user_data["mg_score"] = context.user_data.get("mg_score", 0) + 1
            feedback = "آفرین! درست بود 🎉\nCorrect! 🎉"
        else:
            feedback = f"اشتباه بود! جواب درست: {correct} ❌\nWrong! Correct answer: {correct} ❌"
        context.user_data["mg_index"] = idx + 1
        if context.user_data["mg_index"] >= len(QUESTIONS):
            score = context.user_data.get("mg_score", 0)
            text = f"🏁 بازی تموم شد!\nامتیاز تو: {score} از {len(QUESTIONS)}\n🏁 Game Over!\nYour score: {score}/{len(QUESTIONS)}"
            buttons = [[InlineKeyboardButton("🔄 دوباره | Again", callback_data="menu_minigame")],
                       [InlineKeyboardButton("🔙 بازگشت | Back", callback_data="back_main")]]
            await query.edit_message_text(text, reply_markup=InlineKeyboardMarkup(buttons))
            return
        await query.message.reply_text(feedback)
        await show_question(update, context)
        return

    # ===== Ranks =====
    if data == "menu_ranks":
        buttons = [[InlineKeyboardButton("🔙 بازگشت | Back", callback_data="back_main")]]
        await query.edit_message_text(RANKS, reply_markup=InlineKeyboardMarkup(buttons))
        return

    # ===== Maps =====
    if data == "menu_maps":
        context.user_data["map_page"] = 0
        await show_maps(update, context)
        return

    if data.startswith("map_page_"):
        context.user_data["map_page"] = int(data.replace("map_page_", ""))
        await show_maps(update, context)
        return

    if data.startswith("map_show_"):
        idx = int(data.replace("map_show_", ""))
        m = MAPS[idx]
        text = f"🗺 {m['name']}\n\n💡 {m['tip']}"
        buttons = [[InlineKeyboardButton("🔙 بازگشت | Back", callback_data="menu_maps")]]
        await query.edit_message_text(text, reply_markup=InlineKeyboardMarkup(buttons))
        return

    # ===== Back to Main =====
    if data == "back_main":
        await main_menu(update, context)
        return

async def show_question(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    idx = context.user_data.get("mg_index", 0)
    q = QUESTIONS[idx]
    buttons = [[InlineKeyboardButton(opt, callback_data=f"mg_ans_{opt}")] for opt in q["options"]]
    buttons.append([InlineKeyboardButton("🔙 بازگشت | Back", callback_data="back_main")])
    text = f"❓ سوال {idx+1} از {len(QUESTIONS)}\n{q['q']}"
    await query.message.reply_text(text, reply_markup=InlineKeyboardMarkup(buttons))

async def show_maps(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    page = context.user_data.get("map_page", 0)
    per_page = 5
    start = page * per_page
    end = start + per_page
    buttons = []
    for i, m in enumerate(MAPS[start:end], start=start):
        buttons.append([InlineKeyboardButton(m["name"], callback_data=f"map_show_{i}")])
    nav = []
    if page > 0:
        nav.append(InlineKeyboardButton("⬅️ قبلی | Prev", callback_data=f"map_page_{page-1}"))
    if end < len(MAPS):
        nav.append(InlineKeyboardButton("بعدی | Next ➡️", callback_data=f"map_page_{page+1}"))
    if nav:
        buttons.append(nav)
    buttons.append([InlineKeyboardButton("🔙 بازگشت | Back", callback_data="back_main")])
    await query.edit_message_text(f"🗺 نقشه‌ها (صفحه {page+1}):\n🗺 Maps (Page {page+1}):", reply_markup=InlineKeyboardMarkup(buttons))

# ===== Flask for Render =====
app_flask = Flask(__name__)

@app_flask.route('/')
def health():
    return "Bot is running!"

def run_bot():
    application = Application.builder().token(TOKEN).build()
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CallbackQueryHandler(button_handler))
    print("ربات روشن شد...")
    application.run_polling()

if __name__ == "__main__":
    bot_thread = threading.Thread(target=run_bot)
    bot_thread.start()
    port = int(os.environ.get("PORT", 8080))
    app_flask.run(host="0.0.0.0", port=port)
