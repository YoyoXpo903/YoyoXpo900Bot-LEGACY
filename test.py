import multiprocessing as mp
import tkinter as tk
import discord
import json
import threading
import asyncio
from discord.ext import commands, tasks

################## bot
def createBot():
    intents = discord.Intents.default()
    intents.message_content = True

    bot = commands.Bot(
        command_prefix="$>",
        intents=intents,
        help_command=None
    )

    @bot.command()
    async def ping(ctx: commands.Context):
        await ctx.reply("Pong!")

    @bot.event
    async def on_ready():
        print(f"Successfully started bot as {bot.user}!")

    return bot

bot_loop = None
bot = None
def launchBot():
    global bot_loop
    global bot
    with open("token.json") as file:
        data = json.load(file)

    async def runner():
        global bot_loop
        global bot
        bot_loop = asyncio.get_running_loop()
        bot = createBot()

        try:
            await bot.start(data["token"])
        finally:
            bot_loop = None

    asyncio.run(runner())


# dynamic start/stopping
bot_thread = None
def startBot():
    global bot_thread
    if bot_thread and bot_thread.is_alive():
        return

    bot_thread = threading.Thread(target=launchBot, daemon=True)
    bot_thread.start()

def stopBot():
    if bot_loop and bot.is_ready():
        asyncio.run_coroutine_threadsafe(bot.close(), bot_loop)

############### UI
root = tk.Tk()
root.title("Anti nuke system test")
root.geometry("600x500")

btnStop = tk.Button(root, text="Stop bot", command=stopBot)
btnStop.pack()
btnStart = tk.Button(root, text="Start bot", command=startBot)
btnStart.pack()

# start bot and summon interface
startBot()
root.mainloop()
