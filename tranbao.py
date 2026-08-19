import os
from threading import Thread
import discord
from discord.ext import commands
from flask import Flask

# 1. WEB SERVER GIỮ BOT SỐNG 24/7
app = Flask("")


@app.route("/")
def home():
  return "User Token Status: ONLINE 24/7"


def run():
  port = int(os.getenv("PORT", 8080))
  app.run(host="0.0.0.0", port=port)


def keep_alive():
  t = Thread(target=run)
  t.daemon = True
  t.start()


# 2. KHỞI CHẠY USER BOT
# Dùng commands.Bot của discord.py-self
bot = commands.Bot(command_prefix="!", self_bot=True)


@bot.event
async def on_ready():
  print(f"✅ [ONLINE] Đã treo thành công nick User: {bot.user}")


# 3. KẾT NỐI
if __name__ == "__main__":
  keep_alive()
  TOKEN = os.getenv("DISCORD_TOKEN")

  # Bắt buộc truyền bot=False để Discord nhận diện là tài khoản User
  bot.run(TOKEN, bot=False)
