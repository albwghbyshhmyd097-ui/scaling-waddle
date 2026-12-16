

import os
from Rubika import Bot, Text, Main_Update

TOKEN = os.getenv("RUBIKA_TOKEN")

if not TOKEN:
    raise RuntimeError("RUBIKA_TOKEN is not set")

app = Bot(TOKEN)

@app.message(Text("/start"))
async def start(msg: Main_Update, fsm):
    await app.send_message_simple(
        ChatId=msg.chat_id,
        txt="سلام! ربات مدیریت گروه فعال شد. ❤️\nبرای راهنما /help را بفرست."
    )

@app.message(Text("/help"))
async def help_cmd(msg: Main_Update, fsm):
    await app.send_message_simple(
        ChatId=msg.chat_id,
        txt="راهنمای ربات:\n/start شروع\n/help راهنما"
    )

if __name__ == "__main__":
    app(bot_name="RubikaManager").Run()
