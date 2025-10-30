
import telebot      
bot = telebot.TeleBot('8272326263:AAEZQqZ-2t8pFR60DN1QTz5otHDDsTrfNm4')

@bot.message_handler(commands=['start'])
def welcome(massage):
    bot.send_massage(massage.chat.id , "hello")
bot.polling()