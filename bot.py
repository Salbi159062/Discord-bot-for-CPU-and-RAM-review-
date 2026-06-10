

from dotenv import load_dotenv
import os 
from system import * 
import discord
from discord.ext import commands

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="/", intents=intents)

load_dotenv()
TOKEN = os.getenv("TOKEN")

@bot.command()
async def cpu(ctx):
    await ctx.send(get_cpu_percent())

@bot.command()
async def cores(ctx):
    await ctx.send(get_cpu_cores())

@bot.command()
async def memory(ctx):
    await ctx.send(get_free_memory())

@bot.command()
async def disk(ctx):
    await ctx.send(get_disk_usage())



if __name__ == "__main__":
    bot.run(TOKEN)