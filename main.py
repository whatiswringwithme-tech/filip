import logging

from telegram.ext import ApplicationBuilder, CallbackQueryHandler, CommandHandler, MessageHandler, filters

import bot_handlers
from config import BOT_TOKEN
from keep_alive import keep_alive

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
)
# لاگ‌های شلوغ کتابخانه‌ها رو کم‌حجم‌تر کن
logging.getLogger("httpx").setLevel(logging.WARNING)
logging.getLogger("telegram").setLevel(logging.WARNING)

logger = logging.getLogger(__name__)


def main():
    if not BOT_TOKEN or "PUT_YOUR" in BOT_TOKEN:
        raise RuntimeError(
            "BOT_TOKEN تنظیم نشده. توکن بات رو داخل config.py یا متغیر محیطی BOT_TOKEN ست کن."
        )

    # وب‌سرور keep-alive رو قبل از شروع polling بالا میاریم تا Render سرویس رو زنده تشخیص بده
    keep_alive()

    app = ApplicationBuilder().token(BOT_TOKEN).build()

    app.add_handler(CommandHandler("start", bot_handlers.start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, bot_handlers.handle_message))
    app.add_handler(CallbackQueryHandler(bot_handlers.handle_callback))
    app.add_error_handler(bot_handlers.error_handler)

    logger.info("بات در حال اجراست (polling)...")
    app.run_polling(drop_pending_updates=True, allowed_updates=["message", "callback_query"])


if __name__ == "__main__":
    main()
