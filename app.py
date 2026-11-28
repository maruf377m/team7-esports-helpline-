import telebot
import os
from flask import Flask
import threading
import google.generativeai as genai

# আপনার টোকেনগুলো এখানে বসান
BOT_API_TOKEN = '7327102964:AAERlLQ48PZkO3w2MQqkhWvr7E8CzcGf_98'
GEMINI_API_KEY = 'AQ.Ab8RN6IfN-D3c9uB7qxKC29VqY0mgS0h_nOMo50zjwzMSTCxBw'

# Gemini কনফিগারেশন
genai.configure(api_key=GEMINI_API_KEY)
generation_config = {
    "temperature": 0.7,
    "top_p": 0.95,
    "top_k": 64,
    "max_output_tokens": 1000,
}
model = genai.GenerativeModel(
    model_name="gemini-1.5-flash",
    generation_config=generation_config,
    system_instruction=(
        "You are a helpful and polite customer support assistant for 'Team 7 eSports Helpline'. "
        "You help users with tournament inquiries. "
        "Tournament details: Entry fees start from 5 BDT. Payment methods are bKash and Nagad. "
        "Room ID and password are given 5 minutes before the match."
    )
)

bot = telebot.TeleBot(BOT_API_TOKEN)
app = Flask(__name__)

BKASH_NUMBER = "01751-835152"
NAGAD_NUMBER = "01744-699650"
WHATSAPP_INFO = "WhatsApp: 01751-835152 (https://wa.me/8801751835152)"
TELEGRAM_INFO = "Telegram: @YourTelegramUsername (https://t.me/YourTelegramUsername)"

CONNECT_KEYWORDS = [
    "admin", "এডমিন", "কানেক্ট", "connect", "contact", "کন্টাক্ট",
    "number", "নাম্বার", "whatsapp", "হোয়াটসঅ্যাপ", "হোয়াটসঅ্যাপ",
    "telegram", "টেলিগ্রাম", "কথা বলব", "কথা বলতে", "মানুষ", "human",
    "support", "সাপোর্ট", "মেসেজ দিব", "মেসেজ দিতে"
]

def get_connect_message():
    return (
        "অবশ্যই ভাই/আপু! আপনি চাইলে সরাসরি আমাদের টিমের সাথে কথা বলতে বা মেসেজ দিতে পারেন 😊\n\n"
        "📞 *আমাদের নাম্বারসমূহ:*\n"
        f"• bKash: `{BKASH_NUMBER}`\n"
        f"• Nagad: `{NAGAD_NUMBER}`\n\n"
        "💬 *সরাসরি মেসেজ করুন:*\n"
        f"• {WHATSAPP_INFO}\n"
        f"• {TELEGRAM_INFO}\n\n"
        "WhatsApp বা Telegram-এ মেসেজ দিলে ফ্রি সময় পেলেই দ্রুত রিপ্লাই পেয়ে যাবেন।"
    )

@bot.message_handler(commands=['start', 'help'])
def send_welcome(message):
    welcome_text = (
        "হ্যালো! *Team 7 eSports Helpline*-এ স্বাগতম 🎮😊\n"
        "আমি আছি আপনাকে হেল্প করার জন্য। একদম খোলামেলাভাবে বলেন, টুর্নামেন্ট নিয়ে কী জানতে চান?\n\n"
        "চাইলে নিচের যেকোনো বিষয়ে জিজ্ঞেস করতে পারেন:\n"
        "• রেজিস্ট্রেশন ও স্লট (Entry সর্বনিম্ন ৫ টাকা থেকে শুরু)\n"
        "• পেমেন্ট নাম্বার (bKash / Nagad)\n"
        "• রুম আইডি ও পাসওয়ার্ড (ম্যাচের ৫ মিনিট আগে)\n"
        "• টুর্নামেন্টের নিয়ম\n\n"
        "আর সরাসরি আমাদের WhatsApp বা Telegram-এ কানেক্ট হতে চাইলে শুধু বলুন **'এডমিনের সাথে কথা বলব'** বা **'কন্টাক্ট দেন'**।"
    )
    bot.reply_to(message, welcome_text, parse_mode="Markdown")

@bot.message_handler(func=lambda message: True)
def auto_reply(message):
    msg = message.text.strip().lower()

    if any(k in msg for k in CONNECT_KEYWORDS):
        bot.reply_to(message, get_connect_message(), parse_mode="Markdown")
        return

    try:
        response = model.generate_content(message.text)
        bot.reply_to(message, response.text)
    except Exception as e:
        print(f"Error generating content: {e}")
        fallback_reply = (
            "বুঝেছি! আপনি যা জানতে চেয়েছেন, সেটি নিয়ে আরেকটু পরিষ্কার করে বললে আমার বুঝতে সুবিধা হবে 😊 "
            "জরুরি প্রয়োজনে অ্যাডমিনের সাথে যোগাযোগ করতে 'কানেক্ট' লিখুন।"
        )
        bot.reply_to(message, fallback_reply)

@app.route('/')
def index():
    return "Bot is running!"

def run_bot():
    bot.infinity_polling(skip_pending=True)

if __name__ == '__main__':
    threading.Thread(target=run_bot, daemon=True).start()
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port)
    
