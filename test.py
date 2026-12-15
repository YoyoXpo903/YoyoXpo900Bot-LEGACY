import tkinter as tk
import discord
import json
import threading
import asyncio
import datetime
from discord.ext import commands, tasks

bot_status = "starting..."
def setBotStatus(status: str):
    global on_off_label
    bot_status = str(status)
    on_off_label.config(text=f"BOT STATUS : {bot_status}")
    if status == "starting...":
        on_off_label.config(fg="#f27f0c")
    elif status == "Online":
        on_off_label.config(fg="#0ebe0e")
    elif status == "Offline":
        on_off_label.config(fg="#cd1414")

    else:
        on_off_label.config(fg="#bf08cc")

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
        logs.log(f"Successfully started bot as {bot.user}!")
        setBotStatus("Online")
        warnings_remover.start()
        autoban.start()

    warns = {}
    def warn(guild: str, user: discord.user.User):
        uid = str(user.id)
        if not guild in warns:
            warns[guild] = {}
        if not uid in warns[guild]:
            warns[guild][uid] = 0
        warns[guild][uid] += 1

        logs.log(f"WARNED USER {user.display_name}")
        logs.log(f"USER WARNINGS : {warns[guild][uid]}")
    
    @bot.event
    async def on_guild_channel_delete(channel: discord.abc.GuildChannel):
        async for entry in channel.guild.audit_logs(action=discord.AuditLogAction.channel_delete, limit=1):
            user = entry.user
        guild = str(channel.guild.id)
        warn(guild, user)

    @tasks.loop(seconds=5)
    async def warnings_remover():
        for server in warns:
            for user in warns[server]:
                warns[server][user] -= 1

    @tasks.loop(seconds=0.1)
    async def autoban():
        for server in warns:
            for person in warns[server]:
                uid = warns[server][person]
                if uid >= 15:
                    user = await bot.fetch_user(int(uid))
                    serv = await bot.fetch_guild(int(server))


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
    logs.log("Starting bot, please stand by...")
    setBotStatus("starting...")

def stopBot():
    if bot_loop and bot.is_ready():
        asyncio.run_coroutine_threadsafe(bot.close(), bot_loop)
        logs.log("Bot will stop now.")
        setBotStatus("Offline")

############### UI
class Logging:
    def __init__(self, frame: tk.Frame):
        self.root = frame
        self.index = 0
        self.printed = 0

        self.txt = tk.Text(self.root)
        self.log("Logger has been initialized with success.")
        self.txt.pack()
        self.txt.config(state=tk.DISABLED)

    def getNextIndex(self):
        self.index += 1
        return str(self.index) + ".0"

    def log(self, message: str):
        self.printed += 1
        msg = f"{self.printed} // [{str(datetime.datetime.now())[11:22]}] > " + str(message) + "\n"
        self.txt.config(state=tk.NORMAL)
        self.txt.insert(self.getNextIndex(), msg)
        self.txt.config(state=tk.DISABLED)

root = tk.Tk()
root.title("Anti nuke system test")
root.geometry("600x500")

# on/off label
on_off_label = tk.Label(root, text=f"BOT STATUS : {bot_status}", fg="#f27f0c")
on_off_label.pack(pady=5)
# start/stop bot
startStopbtns = tk.Frame(root)
startStopbtns.pack()
btnStart = tk.Button(startStopbtns, text="Start bot", command=startBot, pady=5, padx=7)
btnStart.grid(padx=15, pady=15, column=1, row=1)
btnStop = tk.Button(startStopbtns, text="Stop bot", command=stopBot, pady=5, padx=7)
btnStop.grid(padx=15, pady=15, column=2, row=1)

# logger
logsTxt = tk.Label(root, text="Logs")
logsTxt.pack(pady=5)
logs = Logging(root)

# start bot and summon interface
startBot()
root.geometry("700x600")
root.mainloop()
