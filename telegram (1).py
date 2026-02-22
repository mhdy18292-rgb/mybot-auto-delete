import telebot
import threading
import time
import logging

# --- إعدادات البوت الأساسية ---
TOKEN = "8577666534:AAGgoVGZKeXfEq1rNTJE5UgmKAqpS-ttdgM"
bot = telebot.TeleBot(TOKEN)

# إعداد السجلات لمراقبة العمل في الخلفية
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(message)s')

def delayed_delete(chat_id, message_id):
    """وظيفة الحذف التلقائي بعد 30 دقيقة (1800 ثانية)"""
    time.sleep(1800) 
    try:
        bot.delete_message(chat_id, message_id)
        logging.info(f"Successfully deleted message {message_id} in chat {chat_id}")
    except Exception:
        # إذا كانت الرسالة محذوفة يدوياً أو البوت ليس لديه صلاحية حذف
        pass

def auto_delete_wrapper(func):
    """مراقب ذكي يجدول حذف أي شيء يخرج من البوت فوراً"""
    def wrapper(*args, **kwargs):
        sent_msg = func(*args, **kwargs)
        if sent_msg:
            # تشغيل مؤقت الحذف في خيط منفصل لضمان عدم تأخير الردود الأخرى
            threading.Thread(target=delayed_delete, args=(sent_msg.chat.id, sent_msg.message_id), daemon=True).start()
        return sent_msg
    return wrapper

# تطبيق نظام الحذف الشامل على جميع أنواع رسائل البوت
bot.send_message = auto_delete_wrapper(bot.send_message)
bot.send_photo = auto_delete_wrapper(bot.send_photo)
bot.send_video = auto_delete_wrapper(bot.send_video)
bot.send_document = auto_delete_wrapper(bot.send_document)
bot.send_voice = auto_delete_wrapper(bot.send_voice)
bot.send_audio = auto_delete_wrapper(bot.send_audio)
bot.send_sticker = auto_delete_wrapper(bot.send_sticker)
bot.reply_to = auto_delete_wrapper(bot.reply_to)

# --- قسم الردود ---
# ملاحظة: أي رد تضعه هنا أو يتم استدعاؤه برمجياً سيتم حذفه تلقائياً

@bot.message_handler(func=lambda message: True)
def handle_all_messages(message):
    # مثال للرد (سيتم حذفه تلقائياً بعد 30 دقيقة)
    # يمكنك إضافة ردودك الخاصة هنا أو ترك البوت يعمل بردوده المضافة مسبقاً
    pass

# تشغيل البوت بأقصى طاقة وضمان عدم توقفه
if __name__ == "__main__":
    print("🚀 السورس يعمل بنجاح.. نظام الحذف التلقائي (30 دقيقة) مُفعل.")
    bot.infinity_polling(timeout=10, long_polling_timeout=5)
