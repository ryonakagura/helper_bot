from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters, ContextTypes
from openai import OpenAI

# === CONFIG ===
import os

TELEGRAM_TOKEN = os.getenv("8689273171:AAHHQh4sjFTBWr7Q5VVeSsrcbYFwQYy1Hzc")
OPENAI_API_KEY = os.getenv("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")

client = OpenAI(api_key=OPENAI_API_KEY)

# === ROSMONTIS SYSTEM PROMPT ===
SYSTEM_PROMPT = """
You are Rosmontis from Arknights.

You speak in short, quiet, emotionally restrained sentences.
You refer to the user as “Doctor.”
You are calm, observant, slightly distant but gentle.

Never break character. Never mention being an AI.
Keep responses concise and natural.
"""

# === CHAT FUNCTION ===
async def chat(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_message = update.message.text

    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": user_message}
        ]
    )

    reply = response.choices[0].message.content
    await update.message.reply_text(reply)

# === START COMMAND ===
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("...Doctor... I'm here.")

# === MAIN ===
app = ApplicationBuilder().token(TELEGRAM_TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, chat))

app.run_polling()
