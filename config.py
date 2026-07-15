import os

# ==============================================================================
# می‌تونی مستقیم اینجا مقدار بدی، یا در Render از بخش Environment Variables ست کنی
# (روش دوم امن‌تره چون توکن‌ها داخل کد لخت نمی‌مونن)
# ==============================================================================

BOT_TOKEN = os.getenv("BOT_TOKEN", "PUT_YOUR_TELEGRAM_BOT_TOKEN_HERE")
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "PUT_YOUR_GEMINI_API_KEY_HERE")

# مدل جمنای مورد استفاده برای خلاصه‌سازی و مرتب‌سازی متن
GEMINI_MODEL = os.getenv("GEMINI_MODEL", "gemini-2.5-flash")

# پورتی که Render خودش به صورت خودکار ست می‌کنه (لازم نیست دستکاری کنی)
PORT = int(os.getenv("PORT", 10000))

# آدرس عمومی سرویس روی Render (خودش این متغیر رو می‌سازه) - برای self-ping استفاده میشه
RENDER_EXTERNAL_URL = os.getenv("RENDER_EXTERNAL_URL", "")

# حداکثر طول متن قبل از اینکه به جای پیام، به صورت فایل ارسال بشه
MAX_TELEGRAM_MESSAGE = 3500

# ترتیب اولویت زبان زیرنویس (اول فارسی، بعد انگلیسی؛ اگه هیچکدوم نبود از هرچی موجوده استفاده میشه)
SUBTITLE_LANGS = ["fa", "en"]

# پوشه موقت برای دانلود فایل‌های زیرنویس قبل از پردازش
TEMP_DIR = "temp_subs"

# حداکثر تعداد ویدیو در یک پلی‌لیست که پردازش میشه (برای جلوگیری از تایم‌اوت/مصرف زیاد API)
MAX_PLAYLIST_VIDEOS = 25

# اگه یوتیوب مدام بلاک می‌کنه، می‌تونی یک فایل کوکی (خروجی extension مثل "Get cookies.txt")
# از یک اکانت لاگین‌شده اکسپورت کنی و مسیرش رو اینجا بدی. اختیاریه و در حالت عادی نیازی نیست.
# مثال: COOKIES_FILE = "cookies.txt"
COOKIES_FILE = os.getenv("COOKIES_FILE", "")
