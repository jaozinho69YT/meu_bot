import telebot
from telebot import types
import time

TOKEN = "8473440165:AAGR4o1WIKdE4wXpkkh7tA2hkZtLPc5QwRo"
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    markup = types.InlineKeyboardMarkup()
    btn = types.InlineKeyboardButton("quero ver uma previa", callback_data="send_image")
    markup.add(btn)
    bot.send_message(
        message.chat.id,
        "Tenho vídeos e fotos só pra você, que despertam desejos proibidos e intensos. "
        "vai ser impossível controlar a vontade louca de me ver. Pronto pra me ver molhadinha? 😈🔥 ",
        reply_markup=markup
    )

@bot.callback_query_handler(func=lambda call: call.data == "send_image")
def callback_send_image(call):
    try:
        with open("apenas comece.jpg", "rb") as foto:
            bot.send_photo(call.message.chat.id, foto, caption="uma fotinha exclusiva para você bb🔥")

        time.sleep(0.5)  # pausa para ordem natural
        bot.send_message(call.message.chat.id, "ficou interessado e quer ver meu corpinho mais de perto amor? 😍")

        time.sleep(0.5)
        # Criar botões um embaixo do outro
        markup2 = types.InlineKeyboardMarkup()
        markup2.add(types.InlineKeyboardButton("BASICO - R$18,90 - 3 fotos 1 video", callback_data="btn1"))
        markup2.add(types.InlineKeyboardButton("PREMIUM - R$22,90 - 5 fotos 3 videos", callback_data="btn2"))
        markup2.add(types.InlineKeyboardButton("EXCLUSIVE - R$29,90 - 10 fotos 10 videos", callback_data="btn3"))

        bot.send_message(
            call.message.chat.id,
            "tenho várias outras fotos prontas só pra voce amorzinho 💞, sabe como é né tenho 19 anos, e um fogo que nunca apaga, quem sabe você consegue apagar rsrs 😈",
            reply_markup=markup2
        )

    except FileNotFoundError:
        bot.send_message(call.message.chat.id, "❌ Arquivo de imagem não encontrado.")

# Handlers para os botões extras
@bot.callback_query_handler(func=lambda call: call.data in ["btn1", "btn2", "btn3"])
def callback_buttons(call):
    respostas = {
        "btn1": "https://app.pushinpay.com.br/service/pay/9f9ccedf-4b2f-446b-b5c3-6beced0473a4",
        "btn2": "https://app.pushinpay.com.br/service/pay/9f9ce0d6-2823-4aaa-b41c-deb5558e236b",
        "btn3": "https://app.pushinpay.com.br/service/pay/9f9ce325-e0ee-4cfe-82f6-9874c483df2b"
    }

    mensagens = {
        "btn1": "Só o começo do fogo que vão fazer seu corpo tremer e sua mente pirar. 😉:",
        "btn2": "Um mergulho profundo no prazer e eu vou seduzir cada um dos seus sentidos e te deixar querendo sempre mais 🔥:",
        "btn3": "A tentação levada ao extremo, onde cada foto e vídeo é pura provocação ardente que vão te fazer perder o controle. 🔞😈:"
    }

    bot.send_message(call.message.chat.id, f"{mensagens[call.data]}\n{respostas[call.data]}")

bot.polling()
