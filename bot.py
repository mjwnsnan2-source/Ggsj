import logging
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

# تفعيل السجلات
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)
logger = logging.getLogger(__name__)

# معرّفات الأوامر
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """أمر البداية"""
    user = update.effective_user
    await update.message.reply_html(
        rf"أهلاً {user.mention_html()}! 👋\n"
        "مرحباً بك في البوت. اكتب /help للمزيد من الأوامر."
    )

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """أمر المساعدة"""
    help_text = """
أوامر البوت المتاحة:
/start - بدء البوت
/help - عرض هذه المساعدة
/hello - رسالة ترحيب
/echo - إعادة الرسالة (مثال: /echo مرحبا)
    """
    await update.message.reply_text(help_text)

async def hello(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """أمر الترحيب"""
    await update.message.reply_text("مرحباً بك في البوت! 😊")

async def echo(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """أمر الصدى - تكرار الرسالة"""
    if context.args:
        text = ' '.join(context.args)
        await update.message.reply_text(f"أنت قلت: {text}")
    else:
        await update.message.reply_text("من فضلك اكتب رسالة بعد الأمر. مثال: /echo مرحبا")

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """معالجة الرسائل العادية"""
    user_message = update.message.text
    logger.info(f"رسالة من {update.effective_user.username}: {user_message}")
    
    # رد بسيط على الرسائل
    await update.message.reply_text(f"لقد استقبلت رسالتك: {user_message}")

async def error_handler(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """معالجة الأخطاء"""
    logger.error(msg="حدث استثناء أثناء معالجة التحديث:", exc_info=context.error)

def main() -> None:
    """بدء البوت"""
    # استبدل "YOUR_BOT_TOKEN" برمز البوت الخاص بك من BotFather
    TOKEN = "YOUR_BOT_TOKEN"
    
    # إنشاء التطبيق
    application = Application.builder().token(TOKEN).build()

    # إضافة معالجات الأوامر
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("help", help_command))
    application.add_handler(CommandHandler("hello", hello))
    application.add_handler(CommandHandler("echo", echo))

    # معالجة الرسائل العادية
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

    # معالج الأخطاء
    application.add_error_handler(error_handler)

    # بدء البوت
    print("🤖 البوت يعمل الآن...")
    application.run_polling()

if __name__ == '__main__':
    main()
