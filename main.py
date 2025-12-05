import os
import telebot

TOKEN = os.getenv("BOT_TOKEN")  # Render vai guardar seu token com segurança
CHAT_ID = "-5082554080"  # seu grupo

bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(message, "Bot de promoções ativado! Envie /oferta para testar.")

@bot.message_handler(commands=['oferta'])
def oferta(message):
    texto = "🔥 Oferta de teste!\nEsse é um exemplo de mensagem enviada pelo bot."
    bot.send_message(CHAT_ID, texto)

print("Bot rodando...")
bot.infinity_polling()
