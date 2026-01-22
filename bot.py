import discord
from discord.ext import commands
import os

intents = discord.Intents.default()
intents.message_content = True
intents.voice_states = True   # ⭐ مهم جداً

bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print("✅ البوت اشتغل")

@bot.command()
async def دخول(ctx):
    if ctx.author.voice:
        channel = ctx.author.voice.channel
        await channel.connect()
        await ctx.send("🎧 دخلت الروم")
    else:
        await ctx.send("❌ ادخل روم صوتي أول")

@bot.command()
async def خروج(ctx):
    if ctx.voice_client:
        await ctx.voice_client.disconnect()
        await ctx.send("👋 طلعت من الروم")
    else:
        await ctx.send("❌ أنا مو في روم")
TOKEN = os.getenv("TOKEN")

import os
bot.run(os.getenv("TOKEN"))
