import discord
from discord.ext import commands
from bot_logic import *
import random
import requests

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='$', intents=intents)

@bot.event
async def on_ready():
    print(f'Estamos logados como {bot.user}')

@bot.command()
async def hello(ctx):
    await ctx.send(f'Olá! eu sou um bot {bot.user}!')

@bot.command()
async def heh(ctx, count_heh = 5):
    await ctx.send("he" * count_heh)

@bot.command()
async def senha(ctx):
    await ctx.send("Sua senha é: " + gen_pass(10))

@bot.command()
async def moeda(ctx):
    await ctx.send(cara_ou_coroa())

@bot.command()
async def emoji(ctx):
    await ctx.send(emoji_aleatorio())

@bot.command()
async def dado(ctx):
    await ctx.send(str(rolar_dado()))

# NOVAS FUNÇÕES

@bot.command()
async def ajuda(ctx):
    await ctx.send(
        "**MENU DE AJUDA**\n"
        "$hello - Apresenta o bot\n"
        "$heh - Repete 'he'\n"
        "$senha - Gera uma senha aleatória\n"
        "$moeda - Cara ou coroa\n"
        "$emoji - Envia um emoji aleatório\n"
        "$dado - Rola um dado\n"
        "$somar 10 20 - Soma dois números\n"
        "$escolher azul vermelho - Escolhe uma opção\n"
        "$inverter texto - Inverte um texto"
        "$meme - Envia um meme aleatório"
        "$duck - Envia uma imagem aleatória de pato\n"
    )

@bot.command()
async def somar(ctx, a: int, b: int):
    await ctx.send(f'Resultado: {a + b}')

@bot.command()
async def escolher(ctx, *opcoes):
    if len(opcoes) < 2:
        await ctx.send('Informe pelo menos duas opções!')
    else:
        await ctx.send(random.choice(opcoes))

@bot.command()
async def inverter(ctx, *, texto):
    await ctx.send(texto[::-1])

@bot.command()
async def meme(ctx):
    import os

    pasta = os.path.join(os.path.dirname(__file__), 'images')

    imagens = os.listdir(pasta)
    imagem = random.choice(imagens)

    caminho = os.path.join(pasta, imagem)

    picture = discord.File(caminho)
    await ctx.send(file=picture)

def get_duck_image_url():
    url = 'https://random-d.uk/api/random'
    res = requests.get(url)
    data = res.json()
    return data['url']


@bot.command()
async def duck(ctx):
    image_url = get_duck_image_url()
    await ctx.send(image_url)

bot.run("TOKEN")
