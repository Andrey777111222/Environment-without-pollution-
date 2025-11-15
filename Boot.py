import telebot
bot = telebot.TeleBot("ТОКЕН")

@bot.message_handler(commands=['start'])
def send_welcome(message):
        bot.reply_to(message,  f'Привет! Я бот {bot.get_me().first_name}! Введи команду: /bye - попрощаться, /hello - поздороваться, /eda - сколько по времени разлагается еда, /paper_karton - сколько по времени разлагается бумага, картон, /plastic - сколько по времени разлагается пластик, /aluminiy - сколько по времени разлагается алюминий, /metal - сколько по времени разлагается железо, /glass - сколько по времени разлагается стекло. ')
@bot.message_handler(commands=['hello'])
def send_hello(message):
        bot.reply_to(message, "Привет! Как дела?")
    
@bot.message_handler(commands=['bye'])
def send_bye(message):
        bot.reply_to(message, "Пока! Удачи!")

@bot.message_handler(commands=['eda'])
def send_eda(message):
        bot.reply_to(message, "Пищевые отходы — 1–2 месяца. Исключение — апельсиновая кожура, которая разлагается от 4 до 6 месяцев.")
    
@bot.message_handler(commands=['paper_karton'])
def send_paper_karton(message):
        bot.reply_to(message, "Бумага и картон — 1–2 месяца, книги или печатная продукция — до двух лет.")

@bot.message_handler(commands=['plastic'])
def send_plastic(message):
        bot.reply_to(message, "Пластиковые бутылки — от 450 до 1000 лет, в зависимости от климата и состава пластика.")

@bot.message_handler(commands=['aluminiy'])
def send_aluminiy(message):
        bot.reply_to(message, "Алюминиевые банки — от 80 до 500 лет.")

@bot.message_handler(commands=['metal'])
def send_metal(message):
        bot.reply_to(message, "Железные банки — около 10 лет.")

@bot.message_handler(commands=['glass'])
def send_glass(message):
        bot.reply_to(message, "Стекло — срок разложения в природе может превышать 1000 лет, при этом специалисты полагают, что стекло до конца не разлагается.")

@bot.message_handler(func=lambda message: True)
def echo_all(message):
        bot.reply_to(message, message.text)


bot.polling()