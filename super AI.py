
from bale import Bot, Message, MenuKeyboardMarkup, MenuKeyboardButton
from openai import AsyncOpenAI

bot = Bot(token="")

ai = AsyncOpenAI(
    api_key="",
    base_url="https://api.gapgpt.app/v1"
)

MODEL = "gemini-2.5-flash-lite"

user = {}

keyboard = MenuKeyboardMarkup()
keyboard.add(MenuKeyboardButton("Consult AI"))


@bot.event
async def on_message(message: Message):

    chat_id = message.chat.id
    text = message.content

    if text == "/start":

        user[chat_id] = False

        await message.reply(
            "Hello! To start the bot, press the button below:",
            components=keyboard
        )

        return

    if text == "Consult AI":

        user[chat_id] = True

        await message.reply("Please ask your question:")

        return

    if user.get(chat_id) == True:

        question = text
        user[chat_id] = False

        await message.reply("We are reviewing your question:")

        try:

            # First response
            r1 = await ai.chat.completions.create(
                model=MODEL,
                messages=[
                    {"role": "user", "content": question}
                ]
            )

            answer1 = r1.choices[0].message.content


            # Second response
            r2 = await ai.chat.completions.create(
                model=MODEL,
                messages=[
                    {"role": "user", "content": "Examine it from another perspective: " + question}
                ]
            )

            answer2 = r2.choices[0].message.content


            # Third response
            r3 = await ai.chat.completions.create(
                model=MODEL,
                messages=[
                    {"role": "user", "content": "Provide an accurate and expert response: " + question}
                ]
            )

            answer3 = r3.choices[0].message.content


            # Fourth response
            r4 = await ai.chat.completions.create(
                model=MODEL,
                messages=[
                    {"role": "user", "content": "Examine all important aspects of this question: " + question}
                ]
            )

            answer4 = r4.choices[0].message.content



            final = await ai.chat.completions.create(
                model=MODEL,
                messages=[
                    {
                        "role": "user",
                        "content": f"""
Review the following four responses.
Extract the important points.
Remove repeated information.
Check for contradictions.
Finally, provide a complete and accurate answer.

First response:
{answer1}

Second response:
{answer2}

Third response:
{answer3}

Fourth response:
{answer4}
"""
                    }
                ]
            )

            answer = final.choices[0].message.content

            # Split the response into 3000-character parts
            for i in range(0, len(answer), 3000):
                part = answer[i:i + 3000]

                await message.reply(part)
        except Exception as e:

            await message.reply("Error connecting to the AI!")

            print("Error type:", type(e).__name__)
            print("Error message:", repr(e))






bot.run()
