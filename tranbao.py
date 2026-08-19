import os
from threading import Thread
import discord
from discord.ext import commands
from flask import Flask

# ==========================================
# 1. NHẬP ID PHÒNG THOẠI BẠN MUỐN TREO
# ==========================================
# Thay chuỗi số bên dưới bằng ID Kênh Thoại (Voice Channel) của bạn
VOICE_CHANNEL_ID = 1522969274195644556 


# ==========================================
# 2. WEB SERVER GIỮ BOT SỐNG 24/7
# ==========================================
app = Flask("")

@app.route('/')
def home():
    return "User Token Voice Status: ONLINE 24/7"

def run():
    port = int(os.getenv("PORT", 8080))
    app.run(host='0.0.0.0', port=port)

def keep_alive():
    t = Thread(target=run)
    t.daemon = True
    t.start()


# ==========================================
# 3. CẤU HÌNH VÀ TỰ ĐỘNG TREO VÀO VOICE
# ==========================================
intents = discord.Intents.default()
bot = commands.Bot(command_prefix="!", self_bot=True, intents=intents)

@bot.event
async def on_ready():
    print(f"✅ [ONLINE] Đã đăng nhập tài khoản: {bot.user}")
    
    # Đặt trạng thái treo nick (Ví dụ: Idle / Treo máy)
    activity = discord.Game(name="Treo Voice 24/7")
    await bot.change_presence(status=discord.Status.idle, activity=activity)

    # Tiến hành kết nối vào phòng thoại
    try:
        channel = bot.get_channel(VOICE_CHANNEL_ID)
        if channel:
            # self_mute=True (Tắt mic), self_deaf=True (Tắt tai nghe)
            await channel.connect(reconnect=True, self_mute=True, self_deaf=True)
            print(f"🔊 [SUCCESS] Đã vào và treo nick thành công trong Voice: {channel.name}")
        else:
            print(f"❌ Không tìm thấy Kênh Thoại với ID: {VOICE_CHANNEL_ID}. Vui lòng kiểm tra lại ID!")
    except Exception as e:
        print(f"❌ Lỗi khi kết nối Voice: {e}")

# ==========================================
# 4. CHẠY CHƯƠNG TRÌNH
# ==========================================
if __name__ == "__main__":
    keep_alive()
    TOKEN = os.getenv("DISCORD_TOKEN")
    bot.run(TOKEN)
