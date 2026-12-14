import discord
from discord.ext import commands

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"FOOTBALLBOT conectado: {bot.user}")

@bot.command()
async def ping(ctx):
    await ctx.send("⚽ FOOTBALLBOT está funcionando!")

# El token se configura como secreto, nunca aquí.
discord.ext
