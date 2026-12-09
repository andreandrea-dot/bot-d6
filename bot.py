import asyncio
import os
import random
import threading
from http.server import BaseHTTPRequestHandler, HTTPServer
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

TOKEN = os.environ.get("BOT_TOKEN")

async def d6(update: Update, context: ContextTypes.DEFAULT_TYPE):
    resultado = random.randint(1, 6)
    await update.message.reply_text(f"🎲 Rolou d6: {resultado}")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Bot de d6 ligado! Use /d6 para rolar.")

def manter_porta_aberta():
    porta = int(os.environ.get("PORT", 10000))
    class Handler(BaseHTTPRequestHandler):
        def do_GET(self):
            self.send_response(200)
            self.end_headers()
            self.wfile.write(b"Bot ligado!")
        def log_message(self, format, *args):
            return
    HTTPServer(("0.0.0.0", porta), Handler).serve_forever()

def main():
    asyncio.set_event_loop(asyncio.new_event_loop())
    threading.Thread(target=manter_porta_aberta, daemon=True).start()
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("d6", d6))
    app.add_handler(CommandHandler("start", start))
    app.run_polling()

if __name__ == "__main__":
    main()
