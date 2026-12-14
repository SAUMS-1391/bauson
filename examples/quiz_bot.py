from bauson import BotClient, filters
from bauson.keyboards import InLine, InLineButton, InLineRow

TOKEN = "YOUR_BOT_TOKEN"

bot = BotClient(TOKEN)
questions = [
    ("پایتخت ایران کدام شهر است؟", ["تهران", "اصفهان", "شیراز"], 0),
    ("کدام گزینه یک زبان برنامه‌نویسی است؟", ["HTML", "Python", "HTTP"], 1),
    ("حاصل 7 × 8 چند می‌شود؟", ["54", "56", "64"], 1),
]
scores = {}
current_question = {}


async def send_question(chat_id, user_id):
    index = current_question.get(user_id, 0)
    if index >= len(questions):
        score = scores.get(user_id, 0)
        await bot.send_message(f"آزمون تموم شد! امتیازت: {score} از {len(questions)}", chat_id=chat_id)
        current_question.pop(user_id, None)
        scores.pop(user_id, None)
        return

    question, options, correct = questions[index]
    buttons = [
        InLineRow(InLineButton(option, callback_data=f"answer:{index}:{number}"))
        for number, option in enumerate(options)
    ]
    await bot.send_message(f"سؤال {index + 1}: {question}", chat_id=chat_id, markup=InLine(*buttons))


@bot.on_update(filters.command("start") | filters.command("quiz"))
async def start_quiz(update):
    user_id = update.user_id
    current_question[user_id] = 0
    scores[user_id] = 0
    await send_question(update.chat_id, user_id)


@bot.on_update(lambda update: update.callback_query is not None)
async def answer(update):
    query = update.callback_query
    try:
        action, question_index, answer_index = query.data.split(":")
        question_index = int(question_index)
        answer_index = int(answer_index)
    except (AttributeError, ValueError):
        await bot.answer_callback_query(query.id, "گزینه معتبر نیست.")
        return

    user_id = query.from_user.id
    if current_question.get(user_id) != question_index:
        await bot.answer_callback_query(query.id, "این سؤال دیگه فعال نیست.")
        return

    if answer_index == questions[question_index][2]:
        scores[user_id] = scores.get(user_id, 0) + 1
        message = "آفرین! جواب درست بود."
    else:
        message = "این یکی درست نبود."

    await bot.answer_callback_query(query.id, message)
    current_question[user_id] += 1
    await send_question(query.message.chat.id, user_id)


bot.run()
