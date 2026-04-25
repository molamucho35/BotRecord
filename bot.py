import os
import asyncio
import random
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, ContextTypes, filters
from apscheduler.schedulers.asyncio import AsyncIOScheduler

TOKEN = os.environ["TOKEN"]
CHAT_ID = os.environ["CHAT_ID"]

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "✅ Bot activo.\n"
        "Comandos:\n"
        "/ahora - aviso con retraso 30-50 seg\n"
        "/help - ayuda\n\n"
        "También puedes escribir: puerta, coche, cocina..."
    )

async def help_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Usa /ahora o escribe puerta/coche/cocina")

async def ahora(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("⏳ Aviso programado...")
    espera = random.randint(30, 50)
    await asyncio.sleep(espera)
    await update.message.reply_text("🚪 Registro disponible")

async def texto(update: Update, context: ContextTypes.DEFAULT_TYPE):
    t = update.message.text.strip()
    await update.message.reply_text(f"✅ Registrado: {t}")

async def aviso_diario(app):
    await app.bot.send_message(chat_id=CHAT_ID, text="🚪 Registro disponible")

async def on_start(app):
    scheduler = AsyncIOScheduler(timezone="Europe/Madrid")
    scheduler.add_job(aviso_diario, "cron", hour=18, minute=0, args=[app])
    scheduler.start()

app = ApplicationBuilder().token(TOKEN).post_init(on_start).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(CommandHandler("help", help_cmd))
app.add_handler(CommandHandler("ahora", ahora))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, texto))

app.run_polling()
