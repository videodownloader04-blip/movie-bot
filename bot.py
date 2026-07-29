import telebot
import os
import re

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
    
    # സിനിമയുടെ പേര് മാത്രം എടുക്കാൻ (ലിങ്ക് ഒഴിവാക്കി)
    movie_name = caption
    for url in urls:
        movie_name = movie_name.replace(url, "")
    movie_name = movie_name.strip()
    
    # സിനിമയുടെ പേര് നൽകിയില്ലെങ്കിൽ ഫോട്ടോ അയച്ചതിന് മറുപടിയായി ഫോട്ടോ സഹിതം അയക്കാൻ
    if not movie_name:
        movie_name = "Malayalam Movie"

    # വരികൾക്കിടയിൽ കൃത്യമായ സ്പേസ് നൽകിയുള്ള ഫോർമാറ്റ്
    formatted_text = f"""🎬 **Movie Name:** {movie_name}

🌐 **Language:** Malayalam

📺 **Quality:** 720p


📥 **Download Now / Watch Now 👇**

{link}"""
    
    # ഉപയോക്താവ് അയച്ച ഫോട്ടോയും ഒപ്പം ഈ ഫോർമാറ്റും തിരികെ അയക്കാൻ (reply_to പകരം send_photo ഉപയോഗിക്കുന്നു)
    photo_id = message.photo[-1].file_id
    bot.send_photo(message.chat.id, photo_id, caption=formatted_text, parse_mode='Markdown')

print("ബോട്ട് പ്രവർത്തിക്കുന്നു...")
bot.polling()
