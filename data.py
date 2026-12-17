# data.py

BASE_URL = "https://raw.githubusercontent.com/sobhan1390ha-stack/MyCodm/main/images/ar/"

# ==================== گان‌ها ====================

GUNS = {
    "AK-117": {
        "file": "AK-117.jpg",
        "attachments": [
            "Monolithic Suppressor",
            "MIP Extended Light Barrel",
            "No Stock",
            "OWC Laser - Tactical",
            "40 Round Extended Mag"
        ]
    },
    "M4": {
        "file": "M4.jpg",
        "attachments": [
            "YKM Integral Suppressor Light",
            "RTC Steady Stock",
            "Long Shot",
            "Underbarrel Launcher",
            "50 Round Extended Mag"
        ]
    },
    "AK-47": {
        "file": "Ak-47.jpg",
        "attachments": [
            "OWC Light Suppressor",
            "OWC Ranger",
            "No Stock",
            "Extended Mag A",
            "Stippled Grip Tape"
        ]
    },
    "ASM10": {
        "file": "ASM10.jpg",
        "attachments": [
            "Tactical Suppressor",
            "Branson",
            "No Stock",
            "OWC Laser - Tactical",
            "40 Round Extended Mag"
        ]
    },
    "LK24": {
        "file": "LK-24.jpg",
        "attachments": [
            "Tactical Suppressor",
            "OWC Marksman",
            "MIP Strike Stock",
            "OWC Laser - Tactical",
            "50 Round Extended Mag"
        ]
    },
    "BK57": {
        "file": "BK-57.jpg",
        "attachments": [
            "Tactical Suppressor",
            "OWC Skeleton Stock",
            "Elite Foregrip",
            "Granulated Grip Tape",
            "7.62 40 Round Reload"
        ]
    },
    "HBRa3": {
        "file": "HBRa3.jpg",
        "attachments": [
            "Monolithic Suppressor",
            "OWC Ranger",
            "Thunderbolt Sling",
            "OWC Laser - Tactical",
            "44 Round Extended Mag"
        ]
    },
    "Man-O-War": {
        "file": "MAN-O-WAR.jpg",
        "attachments": [
            "Colossus Suppressor",
            "MIP Light Barrel (Short)",
            "Classic Red Dot Sight",
            "Full Ammo",
            "Thermite Ammo"
        ]
    },
    "Type 25": {
        "file": "TYPE-25.jpg",
        "attachments": [
            "Monolithic Suppressor",
            "Classic Red Dot Sight",
            "RTC Steady Stock",
            "Sleigh of Hand",
            "Stopping Power Reload"
        ]
    },
    "AS VAL": {
        "file": "AS-VAL.jpg",
        "attachments": [
            "MIP Quick Response Barrel",
            "OWC Skeleton Stock",
            "Ranger Foregrip",
            "Large Extended Mag B",
            "Granulated Grip Tape"
        ]
    },
    "DR-H": {
        "file": "DR-H.jpg",
        "attachments": [
            "Tactical Suppressor",
            "OWC Marksman",
            "No Stock",
            "30 Round OTM Mag",
            "Granulated Grip Tape"
        ]
    },
    "KN-44": {
        "file": "KN44.jpg",
        "attachments": [
            "Monolithic Suppressor",
            "OWC Marksman",
            "OWC Laser - Tactical",
            "38 Round Fast Reload",
            "Granulated Grip Tape"
        ]
    },
    "Swordfish": {
        "file": "SWORDFISH.jpg",
        "attachments": [
            "Monolithic Suppressor",
            "RTC Steady Stock",
            "Sleigh of Hand",
            "Operator Foregrip",
            "Halberd Mag"
        ]
    },
    "M13": {
        "file": "M13.jpg",
        "attachments": [
            "RTC Heavy Long Barrel",
            "No Stock",
            "Sleigh of Hand",
            "OWC Laser - Tactical",
            ".300 RTC Double Stack 40 Round"
        ]
    },
    "CR-56 AMAX": {
        "file": "CR-56-AMAX.jpg",
        "attachments": [
            "MIP Custom Long",
            "MIP Gatekeeper",
            "Ranger Foregrip",
            "Extended Mag A",
            "Granulated Grip Tape"
        ]
    },
    "Krig 6": {
        "file": "KRIG-6.jpg",
        "attachments": [
            "Agency Suppressor",
            "Taskforce Barrel",
            "Classic Red Dot Sight",
            "Field Agent Foregrip",
            "Fast Extended Mag B"
        ]
    },
    "Oden": {
        "file": "ODEN.jpg",
        "attachments": [
            "Tactical Suppressor",
            "OWC Marksman",
            "FMJ",
            "Extended Mag A",
            "Granulated Grip Tape"
        ]
    },
    "Kilo 141": {
        "file": "KILO141.jpg",
        "attachments": [
            "Tactical Suppressor",
            "OWC Marksman",
            "No Stock",
            "Tactical Foregrip A",
            "Large Extended Mag B"
        ]
    },
    "FFAR 1": {
        "file": "FFAR-1.jpg",
        "attachments": [
            "Agency Suppressor",
            "20.3\" Takedown",
            "Tactical Stock",
            "Field Agent Foregrip",
            "Salvo 44 Rnd Fast Mag"
        ]
    },
    "Grau 5.56": {
        "file": "Grau-5.56.jpg",
        "attachments": [
            "Monolithic Suppressor",
            "FSS 20.8\" Nexus",
            "No Stock",
            "60 Round Mags",
            "Cronen Sniper Elite"
        ]
    },
    "Maddox": {
        "file": "MADDOX.jpg",
        "attachments": [
            "Monolithic Silencer Barrel",
            "Agile Stock",
            "Sleigh of Hand",
            "Task Force Quickdraw Grip",
            "Extended Mag A"
        ]
    },
    "Type 19": {
        "file": "TYPE-19.jpg",
        "attachments": [
            "North-Industry Heavyweight Suppressor",
            "Grip Barrel",
            "Agile Stock",
            "Fast Reload Mag",
            "Polymer Grip"
        ]
    },
    "BP50": {
        "file": "BP50.jpg",
        "attachments": [
            "Recoil Booster",
            "LEROY 438mm Rapid",
            "LEROY Custom",
            "Sleigh of Hand",
            ".30 Russian Short 60 Round Drums"
        ]
    },
    "Groza": {
        "file": "GROZA.jpg",
        "attachments": [
            "Agency Suppressor",
            "16.7\" VDV Reinforced",
            "Sleigh of Hand",
            "Field Agent Foregrip",
            "VDV 50 Rnd Fast Mag"
        ]
    },
    "ICR-1": {
        "file": "ICR-1.jpg",
        "attachments": [
            "YKM Integral Suppressor Light",
            "Sleigh of Hand",
            "OWC Laser - Tactical",
            "38 Round Fast Reload",
            "Granulated Grip Tape"
        ]
    },
    "M16": {
        "file": "M-16.jpg",
        "attachments": [
            "Tactical Suppressor",
            "Classic Red Dot Sight",
            "Wild Fire",
            "Operator Foregrip",
            "48 Round Extended Mag"
        ]
    },
    "FR.556": {
        "file": "FR.556.jpg",
        "attachments": [
            "Tactical Suppressor",
            "OWC Ranger",
            "Classic Red Dot Sight",
            "RTC Steady Stock",
            "Extended Mag A"
        ]
    },
    "HVK-30": {
        "file": "HVK-30.jpg",
        "attachments": [
            "Monolithic Suppressor",
            "MIP Light",
            "MIP Strike Stock",
            "Sleigh of Hand",
            "Large Caliber Ammo"
        ]
    },
    "Lachmann-556": {
        "file": "Lachmann-556.jpg",
        "attachments": [
            "Polarfire-S",
            "Lach-12 Barrel",
            "VX Pineapple",
            "60 Round Reload",
            "S-Grip Zero"
        ]
    },
    "BAL-27": {
        "file": "BAL-27.jpg",
        "attachments": [
            "Prowl-IV Barrel",
            "Ardent Tac Stock",
            "Paracord Grip",
            "60 Round Reload",
            "Hammer Grip"
        ]
    },
    "LAG 53": {
        "file": "LAG-53.jpg",
        "attachments": [
            "Tactical Suppressor",
            "XRK Marksman",
            "Classic Red Dot Sight",
            "Operator Foregrip",
            "30 Round Mags"
        ]
    },
    "EM2": {
        "file": "EM2.jpg",
        "attachments": [
            "Agency Suppressor",
            "27.4\" Ranger",
            "Field Agent Foregrip",
            "40 Round Extended Mag",
            "Firm Grip Tape"
        ]
    },
    "Peacekeeper MK2": {
        "file": "Peacekeeper-MK2.jpg",
        "attachments": [
            "Agency Suppressor",
            "Taskforce Barrel",
            "Classic Red Dot Sight",
            "Aim Assist Laser",
            "Double Stack Mag"
        ]
    },
    "Vargo-S": {
        "file": "VARGO-S.jpg",
        "attachments": [
            "Recoil Booster",
            "MIRZOYAN 414MM Custom",
            "Carver Foregrip",
            "7.62X54MMR 60 Round Drums",
            "Taped Grip"
        ]
    },
    "RAM-7": {
        "file": "RAM-7.jpg",
        "attachments": [
            "Monolithic Suppressor",
            "FORGE TAC Eclipse",
            "FTAC Balance",
            "50 Round Reload",
            "Granulated Grip Tape"
        ]
    },
    "XM4": {
        "file": "XM4.jpg",
        "attachments": [
            "Agency Suppressor",
            "13.5\" Reinforced Heavy",
            "Tactical Stock",
            "SALVO 45 Rnd Fast Mag",
            "Field Tape"
        ]
    },
    "Grav": {
        "file": "GRAV.jpg",
        "attachments": [
            "Agency Suppressor",
            "19.8\" Ranger",
            "Bandit Steady Stock",
            "Foregrip",
            "40 Round Fast Reload"
        ]
    },
    "ISO Hemlock": {
        "file": "ISO-Hemlock.jpg",
        "attachments": [
            "Polarfire-S",
            "Fielder-T50",
            "Corio LAZ-44 V3",
            "Bruen Warrior Grip",
            "45 Round Mags"
        ]
    },
    "Cronen Squall": {
        "file": "Cronen-Squall.jpg",
        "attachments": [
            "Polarfire-S",
            "S86.8 16\"",
            "B66 Pad",
            "Semi-Automatic Fire",
            "30 Round Mags"
        ]
    },
}

# ==================== پرک‌ها ====================

PERKS = {
    "🟢 پرک‌های سبز (Green)": (
        "🟢 **پرک‌های سبز – تمرکز روی بقا و سرعت**\n\n"
        "• **Lightweight** – سرعت دویدن رو ۵٪ افزایش می‌ده. مناسب برای راش و جابه‌جایی سریع.\n\n"
        "• **Agile** – سرعت ADS (نشانه‌گیری) و حرکت هنگام نشانه‌گیری رو بهتر می‌کنه. برای اسنایپر و AR مناسب.\n\n"
        "• **Toughness** – لرزش دوربین هنگام تیر خوردن رو کم می‌کنه. توی درگیری‌های نزدیک عالیه.\n\n"
        "• **Recon** – دشمن‌های نزدیک رو روی مینی‌مپ نشون می‌ده. برای آگاهی از موقعیت.\n\n"
        "• **Quick Fix** – بعد از کشتن دشمن سریع‌تر ریجن می‌شی. برای بازی تهاجمی.\n\n"
        "• **Hardline** – امتیاز کمتری برای اسکوراستریک لازم داری. برای گرفتن استریک سریع‌تر.\n\n"
        "• **Amped** – سریع‌تر بین اسلحه و تجهیزات سوییچ می‌کنی.\n\n"
        "• **Gung-Ho** – می‌تونی هنگام دویدن هم شلیک کنی. برای SMG و AR عالیه."
    ),
    "🔴 پرک‌های قرمز (Red)": (
        "🔴 **پرک‌های قرمز – تمرکز روی مقابله و تخریب**\n\n"
        "• **Flak Jacket** – مقاومت در برابر انفجار و نارنجک. توی مولتی‌پلیر خیلی مهمه.\n\n"
        "• **Tactical Mask** – مقاومت در برابر گاز، فلش و استن. برای مقابله با تجهیزات دشمن.\n\n"
        "• **Fast Recover** – سریع‌تر جان می‌گیری. برای بازی‌های طولانی.\n\n"
        "• **Demolition** – آسیب بیشتر به تجهیزات دشمن (تور، مین، UAV).\n\n"
        "• **Martyrdom** – با مرگ، یک نارنجک پرتاب می‌کنی. برای انتقام.\n\n"
        "• **Pin Point** – دشمن‌ها رو از فاصله روی مینی‌مپ نشون می‌ده.\n\n"
        "• **Ghost** – روی مینی‌مپ دشمن دیده نمی‌شی. برای فلنک و کمین.\n\n"
        "• **Cold-Blooded** – توسط AI و اسنایپر دیده نمی‌شی. برای حرکت مخفیانه."
    ),
    "🔵 پرک‌های آبی (Blue)": (
        "🔵 **پرک‌های آبی – تمرکز روی حسگر و پشتیبانی**\n\n"
        "• **Dead Silence** – صدای قدم‌هات رو کم می‌کنه. محبوب‌ترین پرک برای فلنک.\n\n"
        "• **Ghost** – روی مینی‌مپ دشمن دیده نمی‌شی. برای کمین.\n\n"
        "• **Cold-Blooded** – توسط AI و اسنایپر دیده نمی‌شی.\n\n"
        "• **Engineer** – تجهیزات دشمن رو از فاصله می‌بینی. برای خنثی کردن تورها.\n\n"
        "• **Hard Wired** – مقاومت در برابر هک و EMP.\n\n"
        "• **Amped** – سریع‌تر بین اسلحه و تجهیزات سوییچ می‌کنی.\n\n"
        "• **Tactician** – یک تجهیزات اضافه (نارنجک/فلش) با خودت داری.\n\n"
        "• **Alert** – صدای قدم دشمن رو بهتر می‌شنوی."
    ),
}

# ==================== ترفندها ====================

TIPS = [
    "🎯 **حرکت (Movement):** همیشه در حال حرکت باش، ایستادن = مرگ.",
    "🔫 **پیش‌نشانه‌گیری (Pre-aim):** گوشه‌ها رو با نشانه‌گیری جلو ببر.",
    "🎧 **صدا:** با هدفون بازی کن تا صدای قدم دشمن رو بشنوی.",
    "📱 **چهار انگشت (4-Finger Claw):** اگه می‌تونی با ۴ انگشت بازی کن، خیلی سریع‌تر می‌شی.",
    "🎯 **Aim Assist:** توی تنظیمات حتماً روشن باشه (برای موبایل).",
    "🔧 **حساسیت (Sensitivity):** حساسیت رو با سبک خودت تنظیم کن، نه کپی از دیگران.",
    "🏃 **Slide Cancel:** با اسلاید و پرش سریع حرکت کن تا هدف سخت‌تری باشی.",
    "💥 **Reload Cancel:** هنگام ریلود می‌تونی سوییچ کنی و سریع‌تر برگردی.",
    "🧠 **Map Awareness:** همیشه مینی‌مپ رو چک کن.",
    "🎮 **HUD Layout:** دکمه‌ها رو طوری بچین که راحت در دسترس باشن.",
    "🔥 **Slide Jump:** ترکیب اسلاید و پرش برای فرار از تیر.",
    "🎯 **Headshot:** نشانه‌گیری سر دشمن، آسیب بیشتری می‌زنه.",
    "💣 **Smoke + Thermal:** ترکیب دود و دید حرارتی برای دید بهتر.",
    "🛡️ **Cover:** همیشه پشت مانع باش، نه وسط میدون.",
    "⚡ **Quick Reload:** از Reload Cancel برای شلیک سریع‌تر استفاده کن.",
    "🎯 **Drop Shot:** هنگام نشانه‌گیری، سریع بخواب و شلیک کن تا هدف سخت‌تری باشی.",
    "🏃 **Jump Shot:** پرش کوتاه هنگام شلیک برای دشوار کردن هدف‌گیری.",
    "🎮 **Custom Layout:** چیدمان دکمه‌ها رو متناسب با دستت تنظیم کن.",
    "📊 **Check Meta:** هر آپدیت، متای اسلحه‌ها رو چک کن.",
    "🔊 **Footstep Audio:** صدای قدم‌ها رو با هدفون بشنو تا جهت دشمن رو بفهمی.",
]

# ==================== تنظیمات (Settings) ====================

SETTINGS = {
    "🎯 Aim Assist": (
        "**Aim Assist (کمک به نشانه‌گیری)**\n\n"
        "وقتی نزدیک دشمن نشانه می‌ری، بازی خودش کمک می‌کنه نشانه دقیق‌تر بشه.\n\n"
        "• **روشن (On):** برای موبایل **حتماً روشن** باشه.\n"
        "• **خاموش (Off):** فقط برای بازیکن‌های حرفه‌ای که می‌خوان کنترل کامل داشته باشن.\n\n"
        "💡 **توصیه:** توی تنظیمات مولتی و بتل‌رویال، Aim Assist رو روشن کن."
    ),
    "🔫 Fire Button": (
        "**Fire Button (دکمه شلیک)**\n\n"
        "می‌تونی حالت‌های مختلف شلیک رو تنظیم کنی:\n\n"
        "• **Auto:** شلیک خودکار (مناسب AR و SMG)\n"
        "• **Single:** تک‌شلیک (مناسب اسنایپر)\n"
        "• **Burst:** رگبار (مناسب برخی اسلحه‌ها)\n\n"
        "💡 **توصیه:** برای AR و SMG حالت **Auto** رو انتخاب کن."
    ),
    "🖱️ Sensitivity": (
        "**Sensitivity (حساسیت دوربین)**\n\n"
        "هرچی بالاتر، چرخش دوربین سریع‌تر. باید با سبک خودت تنظیم کنی.\n\n"
        "• **پایین:** کنترل بیشتر، چرخش کند\n"
        "• **بالا:** چرخش سریع، کنترل سخت‌تر\n\n"
        "💡 **توصیه:** با سبک خودت تنظیم کن، نه کپی از دیگران."
    ),
    "📱 ADS Sensitivity": (
        "**ADS Sensitivity (حساسیت هنگام نشانه‌گیری)**\n\n"
        "حساسیت دوربین هنگام نشانه‌گیری (ADS). جدا از حساسیت عادی تنظیم می‌شه.\n\n"
        "• **پایین:** نشانه‌گیری دقیق‌تر\n"
        "• **بالا:** چرخش سریع‌تر هنگام نشانه‌گیری\n\n"
        "💡 **توصیه:** برای AR و اسنایپر، ADS Sensitivity رو کمی پایین‌تر بذار."
    ),
    "🎮 Gyroscope": (
        "**Gyroscope (ژیروسکوپ)**\n\n"
        "حرکت گوشی برای نشانه‌گیری. اگه بلدی، خیلی دقیق‌تره.\n\n"
        "• **روشن:** کنترل دقیق‌تر، ولی نیاز به تمرین\n"
        "• **خاموش:** فقط با لمس\n\n"
        "💡 **توصیه:** اگه تازه‌کاری، خاموش باشه. اگه حرفه‌ای، روشن."
    ),
    "🔊 Audio": (
        "**Audio (تنظیمات صدا)**\n\n"
        "• **Master:** صدای کلی بازی\n"
        "• **Music:** موسیقی\n"
        "• **SFX:** صدای شلیک و انفجار\n"
        "• **Voice:** صدای دیالوگ‌ها\n\n"
        "💡 **توصیه:** Master و SFX رو بالا بذار، Music رو کم کن."
    ),
    "📊 Graphics": (
        "**Graphics (گرافیک)**\n\n"
        "• **Low:** FPS بالا، گرافیک ساده\n"
        "• **Medium:** تعادل\n"
        "• **High:** گرافیک زیبا، FPS پایین‌تر\n\n"
        "💡 **توصیه:** برای بازی رقابتی، **Low** رو انتخاب کن."
    ),
    "⚡ Frame Rate": (
        "**Frame Rate (نرخ فریم)**\n\n"
        "• **Low:** ۳۰ FPS\n"
        "• **High:** ۶۰ FPS\n"
        "• **Max:** بالاترین FPS ممکن\n\n"
        "💡 **توصیه:** **High** یا **Max** برای روانی بازی."
    ),
    "🎯 Field of View (FOV)": (
        "**Field of View (میدان دید)**\n\n"
        "زاویه دید دوربین. بالاتر = دید بیشتر، ولی جزئیات کمتر.\n\n"
        "• **پایین:** دید محدود، جزئیات بیشتر\n"
        "• **بالا:** دید بیشتر، جزئیات کمتر\n\n"
        "💡 **توصیه:** برای مولتی‌پلیر، FOV بالا (۷۰-۸۰) خوبه."
    ),
    "🖥️ HUD Layout": (
        "**HUD Layout (چیدمان دکمه‌ها)**\n\n"
        "دکمه‌ها رو هرجا راحت‌تری بذار.\n\n"
        "• **Custom:** چیدمان دلخواه\n"
        "• **Default:** چیدمان پیش‌فرض\n\n"
        "💡 **توصیه:** دکمه‌ها رو طوری بچین که راحت در دسترس باشن."
    ),
    "🎯 Touch Sensitivity": (
        "**Touch Sensitivity (حساسیت لمس)**\n\n"
        "حساسیت صفحه نمایش به لمس.\n\n"
        "💡 **توصیه:** با سبک خودت تنظیم کن."
    ),
    "🔫 Auto Fire": (
        "**Auto Fire (شلیک خودکار)**\n\n"
        "توی برخی حالت‌ها خودکار شلیک می‌کنه.\n\n"
        "💡 **توصیه:** برای AR و SMG روشن باشه."
    ),
    "🎯 Aim Mode": (
        "**Aim Mode (حالت نشانه‌گیری)**\n\n"
        "• **Hold:** نگه دار تا نشانه‌گیری کنه\n"
        "• **Toggle:** یک بار بزن، نشانه‌گیری فعال می‌شه\n\n"
        "💡 **توصیه:** **Hold** برای کنترل بهتر."
    ),
    "🚶 Sprint": (
        "**Sprint (دویدن)**\n\n"
        "• **Auto:** خودکار می‌دوه\n"
        "• **Hold:** نگه دار تا بدوه\n\n"
        "💡 **توصیه:** **Auto** راحت‌تره."
    ),
    "🔧 Quick Weapon Switch": (
        "**Quick Weapon Switch (سوییچ سریع اسلحه)**\n\n"
        "برای جابه‌جایی سریع بین اسلحه‌ها.\n\n"
        "💡 **توصیه:** روشن باشه."
    ),
    "🎯 Gyro Aim": (
        "**Gyro Aim (نشانه‌گیری با ژیروسکوپ)**\n\n"
        "جدا از تنظیمات عادی ژیروسکوپ.\n\n"
        "💡 **توصیه:** اگه با ژیروسکوپ راحتی، روشن کن."
    ),
    "📶 Ping Display": (
        "**Ping Display (نمایش پینگ)**\n\n"
        "برای دیدن کیفیت اینترنت.\n\n"
        "💡 **توصیه:** روشن باشه تا پینگت رو ببینی."
    ),
    "🎮 Controller Support": (
        "**Controller Support (پشتیبانی از دسته)**\n\n"
        "اگه با دسته بازی می‌کنی.\n\n"
        "💡 **توصیه:** اگه با دسته بازی می‌کنی، روشن کن."
    ),
    "🔊 Voice Chat": (
        "**Voice Chat (چت صوتی)**\n\n"
        "• **روشن:** می‌تونی با تیمت حرف بزنی\n"
        "• **خاموش:** صدای کسی رو نمی‌شنوی\n\n"
        "💡 **توصیه:** برای بازی تیمی، روشن باشه."
    ),
    "🎯 Bullet Trails": (
        "**Bullet Trails (رد گلوله)**\n\n"
        "نمایش مسیر گلوله‌ها.\n\n"
        "💡 **توصیه:** روشن باشه تا مسیر گلوله‌ها رو ببینی."
    ),
    "🎯 Motion Blur": (
        "**Motion Blur (تاری حرکت)**\n\n"
        "تاری هنگام حرکت سریع.\n\n"
        "💡 **توصیه:** **خاموش** باشه تا تصویر واضح‌تر باشه."
    ),
    "🎯 Depth of Field": (
        "**Depth of Field (عمق میدان)**\n\n"
        "تاری پس‌زمینه.\n\n"
        "💡 **توصیه:** **خاموش** باشه."
    ),
    "🎯 Shadow": (
        "**Shadow (سایه‌ها)**\n\n"
        "نمایش سایه‌ها.\n\n"
        "💡 **توصیه:** اگه FPS پایین داری، خاموش کن."
    ),
    "🎯 Anti-Aliasing": (
        "**Anti-Aliasing (ضد لبه‌دندان)**\n\n"
        "بهبود کیفیت لبه‌ها.\n\n"
        "💡 **توصیه:** خاموش باشه تا FPS بالا بمونه."
    ),
    "🎯 Auto Pickup": (
        "**Auto Pickup (برداشتن خودکار)**\n\n"
        "برداشتن خودکار آیتم‌ها.\n\n"
        "💡 **توصیه:** روشن باشه."
    ),
    "🎯 Auto Reload": (
        "**Auto Reload (ریلود خودکار)**\n\n"
        "ریلود خودکار وقتی خشاب خالی شد.\n\n"
        "💡 **توصیه:** روشن باشه."
    ),
    "🎯 Aim Assist (BR)": (
        "**Aim Assist در بتل‌رویال**\n\n"
        "کمک به نشانه‌گیری در بتل‌رویال.\n\n"
        "💡 **توصیه:** روشن باشه."
    ),
    "🎯 Quick Chat": (
        "**Quick Chat (چت سریع)**\n\n"
        "پیام‌های سریع برای ارتباط با تیم.\n\n"
        "💡 **توصیه:** فعال باشه."
    ),
    "🎯 Auto Sprint": (
        "**Auto Sprint (دویدن خودکار)**\n\n"
        "خودکار می‌دوه.\n\n"
        "💡 **توصیه:** روشن باشه."
    ),
    "🎯 Look Sensitivity": (
        "**Look Sensitivity (حساسیت نگاه)**\n\n"
        "حساسیت دوربین.\n\n"
        "💡 **توصیه:** با سبک خودت تنظیم کن."
    ),
    "🎯 Scoped Sensitivity": (
        "**Scoped Sensitivity (حساسیت اسنایپر)**\n\n"
        "حساسیت دوربین هنگام اسنایپ.\n\n"
        "💡 **توصیه:** کمی پایین‌تر از حساسیت عادی."
    ),
    "🎯 Throw Sensitivity": (
        "**Throw Sensitivity (حساسیت پرتاب)**\n\n"
        "حساسیت پرتاب نارنجک.\n\n"
        "💡 **توصیه:** با سبک خودت تنظیم کن."
    ),
    "🎯 Vehicle Sensitivity": (
        "**Vehicle Sensitivity (حساسیت وسیله نقلیه)**\n\n"
        "حساسیت کنترل ماشین.\n\n"
        "💡 **توصیه:** با سبک خودت تنظیم کن."
    ),
    "🎯 Invert Look": (
        "**Invert Look (معکوس کردن نگاه)**\n\n"
        "معکوس کردن جهت نگاه.\n\n"
        "💡 **توصیه:** خاموش باشه (مگر اینکه عادت داشته باشی)."
    ),
    "🎯 Vibration": (
        "**Vibration (لرزش)**\n\n"
        "لرزش گوشی هنگام شلیک.\n\n"
        "💡 **توصیه:** خاموش باشه تا باتری کمتر مصرف بشه."
    ),
    "🎯 Low Battery Mode": (
        "**Low Battery Mode (حالت باتری کم)**\n\n"
        "کاهش مصرف باتری.\n\n"
        "💡 **توصیه:** اگه باتری کم داری، روشن کن."
    ),
    "🎯 Screen Record": (
        "**Screen Record (ضبط صفحه)**\n\n"
        "ضبط بازی.\n\n"
        "💡 **توصیه:** اگه می‌خوای ضبط کنی، روشن کن."
    ),
    "🎯 Crosshair": (
        "**Crosshair (نشانه)**\n\n"
        "نشانه وسط صفحه.\n\n"
        "💡 **توصیه:** روشن باشه."
    ),
    "🎯 Hit Marker": (
        "**Hit Marker (نشانگر برخورد)**\n\n"
        "نشانگر وقتی به دشمن می‌زنی.\n\n"
        "💡 **توصیه:** روشن باشه."
    ),
    "🎯 Kill Feed": (
        "**Kill Feed (لیست کشته‌ها)**\n\n"
        "نمایش کشته‌ها.\n\n"
        "💡 **توصیه:** روشن باشه."
    ),
    "🎯 Mini Map": (
        "**Mini Map (مینی‌مپ)**\n\n"
        "نقشه کوچک.\n\n"
        "💡 **توصیه:** روشن باشه."
    ),
    "🎯 Compass": (
        "**Compass (قطب‌نما)**\n\n"
        "جهت‌یابی.\n\n"
        "💡 **توصیه:** روشن باشه."
    ),
    "🎯 Damage Numbers": (
        "**Damage Numbers (اعداد آسیب)**\n\n"
        "نمایش آسیب.\n\n"
        "💡 **توصیه:** روشن باشه."
    ),
    "🎯 Auto Aim": (
        "**Auto Aim (نشانه‌گیری خودکار)**\n\n"
        "نشانه‌گیری خودکار.\n\n"
        "💡 **توصیه:** روشن باشه."
    ),
    "🎯 Quick Scope": (
        "**Quick Scope (اسنایپ سریع)**\n\n"
        "اسنایپ سریع.\n\n"
        "💡 **توصیه:** روشن باشه."
    ),
    "🎯 Auto Fire (BR)": (
        "**Auto Fire در بتل‌رویال**\n\n"
        "شلیک خودکار در بتل‌رویال.\n\n"
        "💡 **توصیه:** روشن باشه."
    ),
    "🎯 Aim Assist (MP)": (
        "**Aim Assist در مولتی‌پلیر**\n\n"
        "کمک به نشانه‌گیری در مولتی‌پلیر.\n\n"
        "💡 **توصیه:** روشن باشه."
    ),
}

# ==================== سوالات کوییز ====================

QUIZ_QUESTIONS = [
    {
        "question": "کدوم اسلحه بیشترین Damage رو داره؟",
        "options": ["AK-47", "Man-O-War", "M4", "ASM10"],
        "answer": "Man-O-War"
    },
    {
        "question": "پرک Dead Silence جزو کدوم دسته‌ست؟",
        "options": ["سبز", "قرمز", "آبی", "هیچکدام"],
        "answer": "آبی"
    },
    {
        "question": "Aim Assist چه کاری انجام می‌ده؟",
        "options": ["کمک به نشانه‌گیری", "افزایش سرعت", "کاهش صدا", "افزایش جان"],
        "answer": "کمک به نشانه‌گیری"
    },
    {
        "question": "کدوم گان بیشترین Fire Rate رو داره؟",
        "options": ["AK-117", "Swordfish", "BP50", "M4"],
        "answer": "BP50"
    },
    {
        "question": "پرک Flak Jacket از چی محافظت می‌کنه؟",
        "options": ["گاز", "انفجار", "فلش", "هک"],
        "answer": "انفجار"
    },
    {
        "question": "پرک Ghost چه کاری انجام می‌ده؟",
        "options": ["افزایش سرعت", "نامرئی شدن روی مینی‌مپ", "کاهش صدا", "افزایش جان"],
        "answer": "نامرئی شدن روی مینی‌مپ"
    },
    {
        "question": "کدوم اسلحه جزو AR (Assault Rifle) هست؟",
        "options": ["DL Q33", "M4", "Fennec", "Locus"],
        "answer": "M4"
    },
    {
        "question": "پرک Quick Fix چه کاری انجام می‌ده؟",
        "options": ["افزایش سرعت", "ریجن سریع بعد از کشتن", "کاهش صدا", "افزایش جان"],
        "answer": "ریجن سریع بعد از کشتن"
    },
    {
        "question": "کدوم تنظیم برای روانی بازی مهم‌تره؟",
        "options": ["Music", "Frame Rate", "Shadow", "Motion Blur"],
        "answer": "Frame Rate"
    },
    {
        "question": "پرک Gung-Ho چه قابلیتی می‌ده؟",
        "options": ["شلیک هنگام دویدن", "نامرئی شدن", "ریجن سریع", "افزایش جان"],
        "answer": "شلیک هنگام دویدن"
    },
    {
        "question": "کدوم اسلحه بیشترین Range رو داره؟",
        "options": ["AK-117", "Swordfish", "Fennec", "M4"],
        "answer": "Swordfish"
    },
    {
        "question": "پرک Hardline چه کاری انجام می‌ده؟",
        "options": ["کاهش امتیاز اسکوراستریک", "افزایش سرعت", "کاهش صدا", "افزایش جان"],
        "answer": "کاهش امتیاز اسکوراستریک"
    },
    {
        "question": "کدوم تنظیم باعث کاهش FPS می‌شه؟",
        "options": ["Frame Rate High", "Graphics High", "Low Battery Mode", "Auto Reload"],
        "answer": "Graphics High"
    },
    {
        "question": "پرک Tactical Mask از چی محافظت می‌کنه؟",
        "options": ["انفجار", "گاز و فلش", "گلوله", "هک"],
        "answer": "گاز و فلش"
    },
    {
        "question": "کدوم اسلحه جزو SMG هست؟",
        "options": ["M4", "AK-47", "Fennec", "DL Q33"],
        "answer": "Fennec"
    },
    {
        "question": "پرک Cold-Blooded چه کاری انجام می‌ده؟",
        "options": ["نامرئی از AI و اسنایپر", "افزایش سرعت", "کاهش صدا", "افزایش جان"],
        "answer": "نامرئی از AI و اسنایپر"
    },
    {
        "question": "کدوم تنظیم برای نشانه‌گیری دقیق‌تر مهمه؟",
        "options": ["ADS Sensitivity", "Music", "Shadow", "Vibration"],
        "answer": "ADS Sensitivity"
    },
    {
        "question": "پرک Lightweight چه قابلیتی می‌ده؟",
        "options": ["افزایش سرعت دویدن", "نامرئی شدن", "ریجن سریع", "افزایش جان"],
        "answer": "افزایش سرعت دویدن"
    },
    {
        "question": "کدوم اسلحه بیشترین Accuracy رو داره؟",
        "options": ["Swordfish", "AK-47", "Fennec", "M4"],
        "answer": "Swordfish"
    },
    {
        "question": "پرک Engineer چه کاری انجام می‌ده؟",
        "options": ["دیدن تجهیزات دشمن", "افزایش سرعت", "کاهش صدا", "افزایش جان"],
        "answer": "دیدن تجهیزات دشمن"
    },
]
