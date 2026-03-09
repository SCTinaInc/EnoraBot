from dotenv import load_dotenv
import os
import discord
from discord.ext import commands

# Charger le token depuis .env
load_dotenv()
TOKEN = os.getenv("TOKEN")

# Configuration du bot
intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix="!", intents=intents)

# Événement ready
@bot.event
async def on_ready():
    print(f"{bot.user} est connecté !")

# Commandes gamer
@bot.command()
async def hello(ctx):
    await ctx.send("Salut ! Je suis Enora 🎮")

@bot.command()
async def ping(ctx):
    await ctx.send("🏓 Pong ! Le bot fonctionne parfaitement !")

@bot.command()
async def dice(ctx):
    import random
    await ctx.send(f"🎲 Tu as lancé un {random.randint(1,6)} !")

@bot.command()
async def game(ctx, *, game_name: str):
    await ctx.send(f"🎮 {ctx.author.name} joue à {game_name} !")

@bot.command()
async def xp(ctx):
    await ctx.send(f"⭐ {ctx.author.name}, tu gagnes 10 XP !")

# Lancer le bot
bot.run(TOKEN)