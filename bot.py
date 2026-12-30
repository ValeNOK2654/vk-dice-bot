import os
import random
from threading import Thread

from flask import Flask
import vk_api
from vk_api.bot_longpoll import VkBotLongPoll, VkBotEventType

app = Flask(__name__)

@app.route("/")
def home():
    return "VK Dice Bot is running!"

TOKEN = os.getenv("TOKEN")
GROUP_ID = 244684726

vk_session = vk_api.VkApi(token=TOKEN)
vk = vk_session.get_api()
longpoll = VkBotLongPoll(vk_session, GROUP_ID)

faces = {
    1: "⚀",
    2: "⚁",
    3: "⚂",
    4: "⚃",
    5: "⚄",
    6: "⚅"
}


def run_bot():
    print("Бот запущен!")

    for event in longpoll.listen():
        if event.type != VkBotEventType.MESSAGE_NEW:
            continue

        message = event.obj.message
        text = message.get("text", "").lower().strip()
        peer_id = message["peer_id"]

        if text == "!кубик":
            value = random.randint(1, 6)

            vk.messages.send(
                peer_id=peer_id,
                random_id=random.randint(1, 2147483647),
                message=f"🎲 Выпало: {value} {faces[value]}"
            )

        elif text == "!2кубика":
            d1 = random.randint(1, 6)
            d2 = random.randint(1, 6)

            vk.messages.send(
                peer_id=peer_id,
                random_id=random.randint(1, 2147483647),
                message=(
                    f"🎲 Первый: {d1} {faces[d1]}\n"
                    f"🎲 Второй: {d2} {faces[d2]}\n\n"
                    f"Сумма: {d1 + d2}"
                )
            )

        elif text == "!монетка":
            result = random.choice(["🟡 Орёл", "⚪ Решка"])

            vk.messages.send(
                peer_id=peer_id,
                random_id=random.randint(1, 2147483647),
                message=result
            )

        elif text == "!d20":
            value = random.randint(1, 20)

            vk.messages.send(
                peer_id=peer_id,
                random_id=random.randint(1, 2147483647),
                message=f"🎲 d20: {value}"
            )


if __name__ == "__main__":
    Thread(target=run_bot, daemon=True).start()

    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)
