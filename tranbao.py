import os
import time
from threading import Thread
import discord
from discord.ext import commands
from flask import Flask

# ==========================================
# 1. WEB SERVER GIỮ BOT SỐNG 24/7 (RENDER)
# ==========================================
app = Flask("")


@app.route("/")
def home():
  return "Bot status: ONLINE 24/7 trên Render!"


def run():
  # Render tự cấp PORT ngầm qua biến môi trường
  port = int(os.getenv("PORT", 8080))
  app.run(host="0.0.0.0", port=port)


def keep_alive():
  t = Thread(target=run)
  t.daemon = True
  t.start()


# ==========================================
# 2. KHỞI CHẠY BOT DISCORD
# ==========================================
intents = discord.Intents.default()
intents.message_content = True  # Cho phép đọc lệnh tin nhắn

bot = commands.Bot(command_prefix="!", intents=intents)


@bot.event
async def on_ready():
  print(f"✅ [ONLINE] Bot đã đăng nhập thành công: {bot.user}")


@bot.command()
async def ping(ctx):
  await ctx.send("Pong! Bot đang chạy 24/7 trên Render cực mượt!")


# ==========================================
# 3. CHẠY CHƯƠNG TRÌNH
# ==========================================
if __name__ == "__main__":
  keep_alive()  # Mở web server ngầm cho Render/UptimeRobot

  # Lấy Token từ Render Environment Variables hoặc thay trực tiếp token của bạn vào bên dưới
  TOKEN = os.getenv("DISCORD_TOKEN")

  bot.run(TOKEN)