import telebot
import os
import re

# Railway-ൽ നിന്നും ടോക്കൺ എടുക്കാൻ
API_TOKEN = os.getenv('BOT_TOKEN')
bot = telebot.TeleBot(API_TOKEN)

# യൂസർ /start എന്ന് ടൈപ്പ് ചെയ്യുമ്പോൾ ബോട്ട് നൽകുന്ന മറുപടി
@bot.message_handler(commands=['start'])
def send_welcome(message):
    welcome_text = "നമസ്കാരം! സിനിമയുടെ പേരും അതിന്റെ ലിങ്കും ക്യാപ്‌ഷനായി നൽകി ഒരു പോസ്റ്റർ ഇവിടേക്ക് അയക്കൂ, ഞാൻ അത് സെറ്റ് ചെയ്ത് തരാം."
    bot.reply_to(message, welcome_text)

# യൂസർ ഫോട്ടോ അയക്കുമ്പോൾ പ്രവർത്തിക്കുന്ന കോഡ്
@bot.message_handler(content_types=['photo'])
def handle_photo(message):
    # ക്യാപ്‌ഷൻ ഉണ്ടെങ്കിൽ അത് എടുക്കുക, ഇല്ലെങ്കിൽ ശൂന്യമാക്കുക
    caption = message.caption if message.caption else ""
    
    # ക്യാപ്‌ഷനിൽ നിന്ന് ലിങ്ക് വേർതിരിച്ചെടുക്കാൻ (http അല്ലെങ്കിൽ https തുടങ്ങുന്നത്)
    urls = re.findall(r'(https?://[^\s]+)', caption, re.IGNORECASE)
    link = urls[0] if urls else "[No Link Provided]"
    
    # ലിങ്ക് ഒഴിച്ചുള്ള ഭാഗം സിനിമയുടെ പേരായി എടുക്കാൻ
    movie_name = caption
    for url in urls:
        movie_name = movie_name.replace(url, "")
    movie_name = movie_name.strip() # അനാവശ്യമായ സ്പേസുകൾ കളയാൻ
    
    # ക്യാപ്‌ഷനിൽ സിനിമയുടെ പേര് നൽകിയില്ലെങ്കിൽ ഡിഫോൾട്ട് പേര് നൽകാൻ
    if not movie_name:
        movie_name = "Movie Name (Please Edit)"

    # തയ്യാറാക്കിയ പുതിയ ഫോർമാറ്റ്
    formatted_text = f"""🎬 **Movie Name:** {movie_name}
🌐 **Language:** Malayalam
📺 **Quality:** 720p

📥 **Download Now / Watch Now 👇**
{link}"""
    
    # ബോട്ട് ഫോർമാറ്റ് ചെയ്ത മെസ്സേജ് തിരികെ അയക്കുന്നു
    bot.reply_to(message, formatted_text, parse_mode='Markdown')

print("ബോട്ട് പ്രവർത്തിക്കുന്നു...")
bot.polling()
