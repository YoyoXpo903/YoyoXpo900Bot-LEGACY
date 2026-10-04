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

# When bot is ready
@bot.event
async def on_ready():
    print(f"\033[1;49;31m>Succesfully started bot as \033[34m{bot.user} \033[1;49;31m!")

# In case u make a command that doesnt exist
@bot.event
async def on_command_error(ctx, error):
    if isinstance(error, commands.CommandNotFound):
        await ctx.reply("Command not found. This command either doesn't exist, or you're a fucking moron and wrote it wrong")

# Purge
@bot.command()
async def purge(ctx, amount):
    try:
        await ctx.channel.purge(limit=int(amount) + 1)
    except ValueError:
        await ctx.reply("Please input a valid integer number or else I will fucking nuke your ass")



# The actually cool stuff
WEBHOOK_URL = "https://discord.com/api/webhooks/1556319168314347622/NfRn2gGekax39Dx_MKE9vpZC5CbxN8v16Mvy6imd7Ku4g5PsAaZI4ZwqgkrkjjbBIf4n"

@bot.command()
async def sendAs(ctx):
    webhook_data = {}
    # get all args without the command
    ALL_ARGS = str(ctx.message.content).removeprefix("$>sendAs ").split(" | ")
    while "" in ALL_ARGS:
        ALL_ARGS.remove("")

    # do stuff with the arguments we get
    webhook_data["username"] = ALL_ARGS[0]
    webhook_data["content"] = ALL_ARGS[1]
    no_delete = ""
    if len(ALL_ARGS) > 2:
        no_delete = ALL_ARGS[2].lower()

    if len(ALL_ARGS) > 3:
        pfp = ctx.message.attachments[0]
        webhook_data["avatar_url"] = pfp.url

    # send the message
    requests.post(WEBHOOK_URL, json=webhook_data)
    if not no_delete == "true":
        await ctx.message.delete()

bot.run(TOKEN)
