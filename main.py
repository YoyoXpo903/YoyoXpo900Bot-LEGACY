TOKEN = "MTM0ODM1Nzg3NjQzMDkzNDA2Nw.G3gaDc.kptpl0EzZbF82C7mpLcHYvVWh6I5MRAvopFdbg"

import discord
import requests
from discord.ext import commands

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(
    command_prefix="$>",
    intents=intents
)

@bot.event
async def on_ready():
    print(f"Connected as {bot.user}")

@bot.command()
async def ping(ctx):
    await ctx.send("Pong !")

@bot.command()
async def purge(ctx, amount):
    try:
        await ctx.channel.purge(limit=int(amount) + 1)
    except ValueError:
        await ctx.reply("Please input a valid integer number or else I will fucking nuke your ass")

@bot.event
async def on_command_error(ctx, error):
    if isinstance(error, commands.CommandNotFound):
        await ctx.reply("Command not found. This command either doesn't exist, or you're a fucking moron and wrote it wrong")



WEBHOOK_URL = "https://discord.com/api/webhooks/1556319168314347622/NfRn2gGekax39Dx_MKE9vpZC5CbxN8v16Mvy6imd7Ku4g5PsAaZI4ZwqgkrkjjbBIf4n"

data = {
    "content": "Oh hello there little fella !",
    "username": "Adrian Christian Hernandez"
}

@bot.command()
async def sendAs(ctx, args):
    ALL_ARGS = str(ctx.command.content).removeprefix("$>sendAs ")
    name = ALL_ARGS.removeprefix("<").split()
    requests.post(WEBHOOK_URL, json=data)

bot.run(TOKEN)