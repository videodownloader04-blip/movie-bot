import telebot
import os
import re
import pytesseract
from PIL import Image

API_TOKEN = os.getenv('BOT_TOKEN')
bot = telebot.TeleBot(API_TOKEN)

@bot.message_handler(content_types=['photo'])
def handle_photo(message):
    file_info = bot.get_file(message.photo[-1].file_id)
    downloaded_file = bot.download_file(file_info.file_path)
    with open("temp.jpg", "wb") as new_file:
        new_file.write(downloaded_file)
    
    # മലയാളം അക്ഷരങ്ങൾ വായിക്കാൻ 'mal' എന്ന് നൽകണം
    movie_name = pytesseract.image_to_string(Image.open("temp.jpg"), lang='mal').strip()
    
    caption = message.caption if message.caption else ""
    urls = re.findall(r'(https?://[^\s]+)', caption, re.IGNORECASE)
    link = urls[0] if urls else ""
    
    if not movie_name:
        movie_name = "Movie Name Found"

    formatted_text = f"🎬 **Movie Name:** {movie_name}\n\n📥 **Download:**\n{link}"
    bot.send_photo(message.chat.id, message.photo[-1].file_id, caption=formatted_text, parse_mode='Markdown')
