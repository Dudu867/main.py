import discord
from discord.ext import commands
from bot_logic import *
import random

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
    await ctx.send("sua senha e: " + gen_pass(10))

@bot.command()
async def roll(ctx, dice: str):
    try:
        rolls, limit = map(int, dice.split('d'))
    except:
        await ctx.send('Use o formato NdN!')
        return

    if rolls < 1 or rolls > 20 or limit < 2 or limit > 100:
        await ctx.send('Quantidade de dados ou lados inválida!')
        return

    result = ', '.join(
        str(random.randint(1, limit))
        for r in range(rolls)
    )

    await ctx.send(result)

bot.run("TOKEN")
