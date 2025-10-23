import logging
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters, ContextTypes

# --- CONFIGURAÇÃO DE LOGS ---
logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO
)

# --- TOKEN DO BOT ---
TOKEN = "8287349731:AAH93WatXPYorBQSQyMWgCeHoye8rHGi3q4"  # Substitua pelo seu token

# --- COMANDOS ---

# /start
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "👋 Olá! Eu sou seu bot.\n"
        "Use /ajuda para ver os comandos disponíveis."
    )

# /ajuda
async def ajuda(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "📌 Comandos disponíveis:\n"
        "/start - Iniciar o bot\n"
        "/ajuda - Mostrar esta mensagem\n"
        "/comprar - Ver pacotes disponíveis"
    )

# /comprar
async def comprar(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "📸 Pacotes disponíveis:\n"
        "1️⃣ Pacote Básico - R$10\n"
        "2️⃣ Pacote Premium - R$25\n\n"
        "Responda com o número do pacote que deseja comprar."
    )

# Mensagens de texto
async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    texto = update.message.text.strip()
    if texto == "1":
        await update.message.reply_text("🔗 Link de pagamento: https://seulinkdepagamento.com/pacote1")
    elif texto == "2":
        await update.message.reply_text("🔗 Link de pagamento: https://seulinkdepagamento.com/pacote2")
    else:
        await update.message.reply_text("Digite /comprar para ver os pacotes disponíveis.")

# --- CONFIGURAÇÃO DO BOT ---
app = ApplicationBuilder().token(TOKEN).build()

# Adicionar handlers
app.add_handler(CommandHandler("start", start))
app.add_handler(CommandHandler("ajuda", ajuda))
app.add_handler(CommandHandler("comprar", comprar))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

# --- RODAR O BOT ---
if __name__ == "__main__":
    print("Bot iniciando...")  # Apenas para teste
    app.run_polling()
