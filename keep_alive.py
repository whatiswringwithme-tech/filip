"""
راه‌حل خواب رفتن بات روی Render (پلن رایگان):

Render سرویس‌های وب رایگان رو بعد از ~۱۵ دقیقه بدون ترافیک HTTP ورودی می‌خوابونه.
یک بات تلگرام که فقط polling می‌کنه، ترافیک HTTP ورودی به سرور نداره (خودش فقط
درخواست خروجی به تلگرام می‌زنه)، پس Render آن را بی‌فعالیت تشخیص می‌ده و می‌خوابونه.

راه‌حل این فایل دو بخشه:
  ۱) یک وب‌سرور Flask سبک بالا میاد که به Render نشون می‌ده سرویس یک "Web Service"
     زنده‌ست (روی همون PORT که Render می‌ده گوش می‌ده).
  ۲) یک ترد پس‌زمینه هر ۱۰ دقیقه یک‌بار به آدرس عمومی خودِ سرویس (RENDER_EXTERNAL_URL،
     که Render خودش خودکار می‌سازه) درخواست GET می‌زنه تا ترافیک ورودی مصنوعی ایجاد بشه
     و Render سرویس رو بیدار نگه داره.

نکته: اگه باز هم نگران خواب رفتن هستی، بهترین کار اضافه‌کردنِ یک UptimeRobot یا
cron-job.org هست که هر ۵-۱۰ دقیقه به آدرس سرویس درخواست بزنه؛ این روش مستقل از
کد بوده و مطمئن‌تره. ترد self-ping پایین صرفاً یک لایه اطمینان اضافیه.
"""

import logging
import threading
import time

from flask import Flask

from config import PORT, RENDER_EXTERNAL_URL

logging.getLogger("werkzeug").setLevel(logging.ERROR)
logger = logging.getLogger(__name__)

app = Flask(__name__)


@app.route("/")
def home():
    return "Bot is alive!", 200


@app.route("/ping")
def ping():
    return "pong", 200


def _run_flask():
    app.run(host="0.0.0.0", port=PORT)


def _self_ping_loop():
    if not RENDER_EXTERNAL_URL:
        logger.info(
            "RENDER_EXTERNAL_URL تنظیم نشده؛ self-ping غیرفعاله. "
            "پیشنهاد میشه یک سرویس مانیتورینگ خارجی (مثل UptimeRobot) هم اضافه کنی."
        )
        return

    import requests

    url = RENDER_EXTERNAL_URL.rstrip("/") + "/ping"
    while True:
        time.sleep(600)  # هر ۱۰ دقیقه (کمتر از حد ۱۵ دقیقه‌ای Render)
        try:
            requests.get(url, timeout=15)
            logger.info("Self-ping موفق بود.")
        except Exception as e:
            logger.warning(f"Self-ping ناموفق بود: {e}")


def keep_alive():
    threading.Thread(target=_run_flask, daemon=True).start()
    threading.Thread(target=_self_ping_loop, daemon=True).start()
