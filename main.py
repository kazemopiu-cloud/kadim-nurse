import telebot
from telebot import types

TOKEN = "9026276665:AAE_Tcnkeq0jkGCusbVTIhyEpb3KLDY15BY"
bot = telebot.TeleBot(TOKEN)

OPTIONS = {
    "opt_1": {"label": "1️⃣ الخيار الأول", "file_path": "files/option1.pdf", "fallback_url": "https://example.com/1.pdf"},
    "opt_2": {"label": "2️⃣ الخيار الثاني", "file_path": "files/option2.pdf", "fallback_url": "https://example.com/2.pdf"},
    "opt_3": {"label": "3️⃣ الخيار الثالث", "file_path": "files/option3.pdf", "fallback_url": "https://example.com/3.pdf"},
    "opt_4": {"label": "4️⃣ الخيار الرابع", "file_path": "files/option4.pdf", "fallback_url": "https://example.com/4.pdf"},
    "opt_5": {"label": "5️⃣ الخيار الخامس", "file_path": "files/option5.pdf", "fallback_url": "https://example.com/5.pdf"},
    "opt_6": {"label": "6️⃣ الخيار السادس", "file_path": "files/option6.pdf", "fallback_url": "https://example.com/6.pdf"},
}

def main_menu():
    markup = types.InlineKeyboardMarkup(row_width=2)
    buttons = [
        types.InlineKeyboardButton(text=data["label"], callback_data=key)
        for key, data in OPTIONS.items()
    ]
    markup.add(*buttons)
    return markup

@bot.message_handler(commands=["start", "menu"])
def send_welcome(message):
    bot.send_message(
        message.chat.id,
        "أهلاً بك في بوت @Nursekadim_bot 👨‍⚕️🩺\nاختر أحد الخيارات الستة التالية:",
        reply_markup=main_menu()
    )

@bot.callback_query_handler(func=lambda call: call.data in OPTIONS)
def handle_option(call):
    item = OPTIONS[call.data]
    bot.answer_callback_query(call.id, text=f"جاري تجهيز: {item['label']}")
    try:
        with open(item["file_path"], "rb") as doc:
            bot.send_document(call.message.chat.id, doc, caption=item["label"])
    except FileNotFoundError:
        bot.send_message(
            call.message.chat.id,
            f"📌 {item['label']}\nالملف المحلي غير مرفوع بعد، يمكنك تحميله من الرابط:\n{item['fallback_url']}"
        )

if __name__ == "__main__":
    print("Bot is running...")
    bot.infinity_polling(skip_pending=True)
