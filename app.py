import os
from flask import Flask, request, jsonify

app = Flask(__name__)

BKASH_NUMBER = "01751-835152"
NAGAD_NUMBER = "01744-699650"
WHATSAPP_INFO = "WhatsApp: 01751-835152 (https://wa.me/8801751835152)"
TELEGRAM_INFO = "Telegram: @YourTelegramUsername (https://t.me/YourTelegramUsername)"

CONNECT_KEYWORDS = [
    "admin", "এডমিন", "কানেক্ট", "connect", "contact", "কন্টাক্ট",
    "number", "নাম্বার", "whatsapp", "হোয়াটসঅ্যাপ", "হোয়াটসঅ্যাপ",
    "telegram", "টেলিগ্রাম", "কথা বলব", "কথা বলতে", "মানুষ", "human",
    "support", "সাপোর্ট", "মেসেজ দিব", "মেসেজ দিতে"
]

def connect_reply():
    return (
        "অবশ্যই ভাই/আপু! আপনি চাইলে সরাসরি আমাদের টিমের সাথে কথা বলতে বা মেসেজ দিতে পারেন 😊\n\n"
        "📞 *আমাদের নাম্বারসমূহ:*\n"
        f"• bKash: `{BKASH_NUMBER}`\n"
        f"• Nagad: `{NAGAD_NUMBER}`\n\n"
        "💬 *সরাসরি মেসেজ করুন:*\n"
        f"• {WHATSAPP_INFO}\n"
        f"• {TELEGRAM_INFO}\n\n"
        "WhatsApp বা Telegram-এ মেসেজ দিলে ফ্রি সময় পেলেই দ্রুত রিপ্লাই পেয়ে যাবেন। আর কোনো প্রশ্ন থাকলে নির্দ্বিধায় এখানেও বলতে পারেন!"
    )

@app.route("/", methods=["GET"])
def home():
    return "Team 7 eSports Helpline Server is Running!", 200

@app.route("/message", methods=["POST"])
def handle_message():
    data = request.get_json(silent=True) or {}
    msg = str(data.get("message", "")).strip().lower()

    if any(k in msg for k in CONNECT_KEYWORDS):
        return jsonify({"reply": connect_reply()})

    if any(k in msg for k in ["hi", "hello", "hey", "সালাম", "আসসালামু", "হাই", "হ্যালো", "কেমন আছ", "ভাই", "আপু"]):
        return jsonify({"reply": (
            "হ্যালো! *Team 7 eSports Helpline*-এ স্বাগতম 🎮😊\n"
            "আমি আছি আপনাকে হেল্প করার জন্য। একদম খোলামেলাভাবে বলেন, টুর্নামেন্ট নিয়ে কী জানতে চান?\n\n"
            "চাইলে নিচের যেকোনো বিষয়ে জিজ্ঞেস করতে পারেন:\n"
            "• রেজিস্ট্রেশন ও স্লট (Entry সর্বনিম্ন ৫ টাকা থেকে শুরু)\n"
            "• পেমেন্ট নাম্বার (bKash / Nagad)\n"
            "• রুম আইডি ও পাসওয়ার্ড (ম্যাচের ৫ মিনিট আগে)\n"
            "• টুর্নামেন্টের নিয়ম\n\n"
            "আর সরাসরি আমাদের WhatsApp বা Telegram-এ কানেক্ট হতে চাইলে শুধু বলুন **'এডমিনের সাথে কথা বলব'** বা **'কন্টাক্ট দেন'**।"
        )})

    elif any(k in msg for k in ["1", "reg", "registration", "রেজিস্ট্রেশন", "স্লট", "জয়েন", "join"]):
        return jsonify({"reply": (
            "রেজিস্ট্রেশন করা একদম সহজ! 🎮\n"
            "আমাদের টুর্নামেন্টে এন্ট্রি **সর্বনিম্ন ৫ টাকা থেকে শুরু**। আপনি রেজিস্ট্রেশন ফর্ম পূরণ করে এন্ট্রি ফি পাঠিয়ে পেমেন্টের স্ক্রিনশট দিলেই যাচাই শেষে আপনার স্লট কনফার্ম হয়ে যাবে।\n\n"
            "Registration is simple: entry starts from **minimum 5 Taka**. Fill out the form, send the fee, and share the payment screenshot to confirm your slot.\n\n"
            "পেমেন্ট নাম্বার লাগলে বলুন **'পেমেন্ট'** আর সরাসরি কথা বলতে চাইলে বলুন **'কানেক্ট'**."
        )})

    elif any(k in msg for k in ["2", "pay", "payment", "fee", "পেমেন্ট", "ফি", "bkash", "nagad", "বিকাশ", "নগদ", "টাকা"]):
        return jsonify({"reply": (
            "টাকা পাঠানোর ডিটেইলস নিচে দিয়ে দিলাম 💳👇\n"
            "• এন্ট্রি ফি: **সর্বনিম্ন ৫ টাকা থেকে শুরু** (Minimum 5 Taka)\n"
            f"• **bKash (বিকাশ):** `{BKASH_NUMBER}`\n"
            f"• **Nagad (নগদ):** `{NAGAD_NUMBER}`\n\n"
            "Send Money করার সময় রেফারেন্সে আপনার টিমের নাম লিখে রাখবেন এবং স্ক্রিনশট পাঠিয়ে দেবেন। কোনো ঝামেলা মনে হলে বলুন **'কানেক্ট'**—আমি WhatsApp/Telegram দিয়ে দিচ্ছি!"
        )})

    elif any(k in msg for k in ["3", "room", "id", "pass", "password", "রুম", "আইডি", "পাসওয়ার্ড", "কখন দিবে"]):
        return jsonify({"reply": (
            "রুম আইডি ও পাসওয়ার্ড নিয়ে টেনশন নিয়েন না 🔑\n"
            "ম্যাচ শুরু হওয়ার ঠিক **৫ মিনিট আগে** অফিসিয়াল গ্রুপে রুম আইডি ও পাসওয়ার্ড দিয়ে দেওয়া হবে। তাই ম্যাচের কয়েক মিনিট আগেই রেডি থাকবেন!\n\n"
            "Room ID & Password will be shared in the official group **5 minutes before** the match starts."
        )})

    elif any(k in msg for k in ["4", "rule", "rules", "নিয়ম", "নিয়মাবলি", "পয়েন্ট", "point"]):
        return jsonify({"reply": (
            "আমাদের টুর্নামেন্টের নিয়মগুলো বেশ সহজ ও পরিষ্কার 📜:\n"
            "• এখানে কোনো পয়েন্ট সিস্টেম নেই; নির্ধারিত নিয়মেই খেলা হবে።\n"
            "• ঠিক সময়ে রুমে ঢুকে যাবেন—দেরি করলে বা নেট/ডিসকানেক্ট হলে রিমেক দেওয়া হবে না।\n"
            "• হ্যাক, প্যানেল, টিমিং বা কোনো গ্লিচ একদম নিষিদ্ধ; ধরা পড়লে সরাসরি ডিসকোয়ালিফাই করা হবে।\n\n"
            "Join on time (no rematch for late/disconnect), and strictly no hacks, panels, teaming, or glitches."
        )})

    elif any(k in msg for k in ["5", "help", "সাহায্য", "মেনু", "menu", "অপশন"]):
        return jsonify({"reply": (
            "আমি এভাবে সাহায্য করতে পারি 🛠️:\n"
            "• **Registration** (এন্ট্রি সর্বনিম্ন ৫ টাকা থেকে শুরু)\n"
            "• **Payment** (`01751-835152` bKash / `01744-699650` Nagad)\n"
            "• **Room ID** (ম্যাচের ৫ মিনিট আগে)\n"
            "• **Rules** (খেলার নিয়ম)\n\n"
            "আর আমাদের সাথে সরাসরি WhatsApp বা Telegram-এ কানেক্ট হতে চাইলে শুধু **'কানেক্ট'** বা **'এডমিন'** লিখুন!"
        )})

    else:
        return jsonify({"reply": (
            "বুঝেছি! আপনি যা জানতে চেয়েছেন, সেটি নিয়ে আরেকটু পরিষ্কার করে বললে আমার বুঝতে সুবিধা হবে 😊\n"
            "আপনি চাইলে রেজিস্ট্রেশন, পেমেন্ট (সর্বনিম্ন ৫ টাকা), ৫ মিনিট আগে রুম আইডি, বা নিয়ম সম্পর্কে জিজ্ঞেস করতে পারেন।\n\n"
            "আর আপনি যদি সরাসরি আমাদের নাম্বার বা **WhatsApp / Telegram** কন্টাক্ট চান, তাহলে শুধু **'কানেক্ট'** বা **'এডমিন'** লিখে পাঠান—আমি এখনই দিয়ে দিচ্ছি!"
        )})

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
  
