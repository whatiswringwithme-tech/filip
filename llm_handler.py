import asyncio
import logging

from google import genai

from config import GEMINI_API_KEY, GEMINI_MODEL

logger = logging.getLogger(__name__)

_client = genai.Client(api_key=GEMINI_API_KEY)

# حداکثر کاراکتری که به مدل می‌فرستیم (برای جلوگیری از رد شدن از سقف کانتکست)
_MAX_INPUT_CHARS = 150_000

SUMMARY_PROMPT = """متن زیر رونوشت (ترنسکریپت) یک یا چند ویدیوی یوتیوب است.
یک خلاصه‌ی روان، دقیق و ساختاریافته از نکات کلیدی آن به زبان فارسی بنویس.
از تیتر و بولت‌پوینت برای خوانایی بهتر استفاده کن. اگر چند ویدیو باشه، برای هرکدوم
یک بخش جدا با عنوان همون ویدیو بنویس. چیزی رو از خودت اضافه نکن، فقط بر اساس متن باش.

متن:
\"\"\"
{text}
\"\"\"
"""

CLEAN_PROMPT = """متن زیر رونوشت خام یک یا چند ویدیوی یوتیوب است که فاقد علائم نگارشی،
پاراگراف‌بندی درست و ساختار مناسبه (معمولاً حاصل زیرنویس خودکار یوتیوبه).
آن را ویرایش کن: علائم نگارشی، پاراگراف‌بندی و ساختار جمله‌ها رو اصلاح کن، غلط‌های
احتمالی تشخیص گفتار رو در حد امکان تصحیح کن، ولی محتوا و معنای اصلی رو کاملاً حفظ کن
و چیزی حذف یا اضافه نکن. خروجی رو به همون زبانی که متن ورودیه بنویس (فارسی یا انگلیسی).

متن:
\"\"\"
{text}
\"\"\"
"""


def _call_gemini_sync(prompt: str) -> str:
    response = _client.models.generate_content(model=GEMINI_MODEL, contents=prompt)
    return response.text


async def _generate(prompt: str) -> str:
    loop = asyncio.get_event_loop()
    try:
        return await loop.run_in_executor(None, _call_gemini_sync, prompt)
    except Exception as e:
        logger.exception("خطا در فراخوانی Gemini API")
        raise RuntimeError(f"خطا در ارتباط با هوش مصنوعی: {e}") from e


async def summarize_text(text: str) -> str:
    text = text[:_MAX_INPUT_CHARS]
    return await _generate(SUMMARY_PROMPT.format(text=text))


async def clean_text(text: str) -> str:
    text = text[:_MAX_INPUT_CHARS]
    return await _generate(CLEAN_PROMPT.format(text=text))
