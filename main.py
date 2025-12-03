import discord
from discord.ext import commands
import os

token = os.getenv("TOKEN")

bot = commands.Bot(command_prefix="!", intents=discord.Intents.all())

@bot.event
async def on_ready():
    print("Bot is online!")

@bot.command()
async def ping(ctx):
    await ctx.send("Pong!")

bot.run(token)
