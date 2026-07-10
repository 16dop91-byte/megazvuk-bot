import os
import threading
from http.server import BaseHTTPRequestHandler, HTTPServer
import telebot

# ==== НАСТРОЙКА БОТА ====
TOKEN = "8962911096:AAE_0TxBw0wbxi6uyYFB8XWkm83eZcbIRK8"
CHANNEL_ID = "@Mega_Zvuk66" 

bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start', 'help'])
def send_welcome(message):
    bot.reply_to(message, "Привет! Отправь мне видео с описанием, и я перешлю его в канал!")

@bot.message_handler(content_types=['video'])
def handle_video(message):
    chat_id = message.chat.id
    bot.send_message(chat_id, "⏳ Видео получено! Начинаю публикацию...")
    
    caption = message.caption if message.caption else ""
    file_id = message.video.file_id
    
    results = {}
    
    try:
        bot.send_video(CHANNEL_ID, file_id, caption=caption)
        results["Telegram"] = "✅ Успешно!"
    except Exception as e:
        results["Telegram"] = f"❌ Ошибка: {str(e)}"
        
    results["YouTube Shorts"] = "⏳ Заглушка (в разработке)"
    results["TikTok"] = "⏳ Заглушка (в разработке)"
    
    report = "📊 Отчет о публикации:\n"
    for net, status in results.items():
        report += f"• {net}: {status}\n"
        
    bot.send_message(chat_id, report)

def run_bot():
    bot.infinity_polling()

class SimpleHTTPRequestHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header('Content-type', 'text/plain; charset=utf-8')
        self.end_headers()
        self.wfile.write("Бот работает!".encode('utf-8'))

def run_http_server():
    port = int(os.environ.get("PORT", 8000))
    server = HTTPServer(('0.0.0.0', port), SimpleHTTPRequestHandler)
    server.serve_forever()

if __name__ == "__main__":
    bot_thread = threading.Thread(target=run_bot)
    bot_thread.daemon = True
    bot_thread.start()
    run_http_server()
