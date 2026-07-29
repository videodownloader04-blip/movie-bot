import telebot
import os
import re

# Railway-ൽ നിന്നും ടോക്കൺ എടുക്കാൻ
API_TOKEN = os.getenv('BOT_TOKEN')
bot = telebot.TeleBot(API_TOKEN)

@bot.message_handler(commands=['start'])
def send_welcome(message):
    welcome_text = "നമസ്കാരം! സിനിമയുടെ പേരും ലിങ്കും ക്യാപ്‌ഷനായി നൽകി ഫോട്ടോ അയക്കൂ."
    bot.reply_to(message, welcome_text)

@bot.message_handler(content_types=['photo'])
def handle_photo(message):
    caption = message.caption if message.caption else ""
    
    # ലിങ്ക് വേർതിരിച്ചെടുക്കാൻ
    urls = re.findall(r'(https?://[^\s]+)', caption, re.IGNORECASE)
    link = urls[0] if urls else ""
    
    # സിനിമയുടെ പേര് ക്യാപ്‌ഷനിൽ നിന്ന് എടുക്കാൻ
    movie_name = caption
    for url in urls:
        movie_name = movie_name.replace(url, "")
    movie_name = movie_name.strip()
    
    if not movie_name:
        movie_name = "Malayalam Movie"

    formatted_text = f"""🎬 **Movie Name:** {movie_name}

🌐 **Language:** Malayalam

📺 **Quality:** 720p


📥 **Download Now / Watch Now 👇**

{link}"""
    
    # ഫോട്ടോ സഹിതം മെസ്സേജ് അയക്കാൻ
    photo_id = message.photo[-1].file_id
    bot.send_photo(message.chat.id, photo_id, caption=formatted_text, parse_mode='Markdown')

print("Bot is running...")
bot.polling()
