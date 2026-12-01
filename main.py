import discord
import os
from discord.ext import commands
from flask import Flask
import threading

app = Flask(__name__)
@app.route('/')
def home():
    return "Gustavo ta vivo!"

def run_web():
    app.run(host='0.0.0.0', port=10000)

threading.Thread(target=run_web).start()

intents = discord.Intents.default()
bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"Logado como {bot.user}")
    try:
        await bot.tree.sync()
        print("Comandos sincronizados")
    except Exception as e:
        print(e)

@bot.tree.command(name="ping", description="Testa se o Gustavo ta vivo")
async def ping(interaction: discord.Interaction):
    await interaction.response.send_message("Pong! Tô vivo, Gatinho!")

bot.run(os.environ.get("DISCORD_TOKEN"))
