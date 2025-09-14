import os
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, CallbackQueryHandler, ContextTypes

BOT_TOKEN = os.getenv("BOT_TOKEN")

WELCOME = (
    "Benvenuto 👋\n"
    "Scegli cosa ti interessa:\n"
    "• 🤝 Collaborare con il team\n"
    "• ℹ️ Capire come funziona il ricavo etico\n"
    "• 👀 Solo curiosità"
)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = InlineKeyboardMarkup([
        [InlineKeyboardButton("🤝 Collaborare", callback_data="collaborare")],
        [InlineKeyboardButton("ℹ️ Capire", callback_data="capire")],
        [InlineKeyboardButton("👀 Curiosità", callback_data="curiosita")]
    ])
    await update.message.reply_text(WELCOME, reply_markup=keyboard)

async def on_choice(update: Update, context: ContextTypes.DEFAULT_TYPE):
    q = update.callback_query
    await q.answer()
    choice = q.data

    if choice == "collaborare":
        msg = (
            "🚀 Ottimo! Cerco persone affidabili e curiose.\n"
            "Poche ore a settimana, percorso guidato.\n\n"
            "📆 Presentazione martedì ore 21:00.\n"
            "Scrivimi in privato 👉 @ricavoetico"
        )
    elif choice == "capire":
        msg = (
            "ℹ️ In breve:\n"
            "• L’oro protegge il potere d’acquisto nel lungo periodo\n"
            "• Il risparmio intelligente libera liquidità\n"
            "• Insieme possono diventare ricavo etico\n\n"
            "Vuoi approfondire? 👉 @ricavoetico"
        )
    else:
        msg = (
            "👀 Nessun problema!\n"
            "Resta aggiornato senza impegno.\n\n"
            "Quando vuoi, scrivimi in privato 👉 @ricavoetico"
        )

    await q.edit_message_text(msg)

def main():
    app = ApplicationBuilder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(on_choice))
    app.run_polling()

if __name__ == "__main__":
    main()
