import discord
from discord.ext import commands
intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix='$', intents=intents)
import os, random
import requests


@bot.event
async def on_ready():
    print(f'We have logged in as {bot.user}')
@bot.command()
async def hello(ctx):
    await ctx.send(f'Hola, soy un bot {bot.user}!')
@bot.command()
async def memes_programacion(ctx):
    i_azar = random.choice(os.listdir("Imagenes"))
    with open("Imagenes/imagen2.jpg", "rb") as imagen:
        foto = discord.File(imagen)
        await ctx.send(file=foto)
        
        
def get_duck_image_url():    
    url = 'https://random-d.uk/api/random'
    res = requests.get(url)
    data = res.json()
    return data['url']


@bot.command('duck')
async def duck(ctx):
    image_url = get_duck_image_url()
    await ctx.send(image_url)

#prueba1
bot.run("")