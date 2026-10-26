import discord
import requests
import json
import random
import os
from discord.ext import commands, tasks

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(
    command_prefix="$>",
    intents=intents,
    help_command=None
)

# cooldown (that we must define before the "when bot is ready")
@tasks.loop(seconds=1)
async def startCooldown():
    with open("cooldown.json", "r") as file:
        data = json.load(file)

    for server in data:
        for users in list(data[server]):
            if data[server][users] > 0: data[server][users] -= 1
            if data[server][users] <= 0: del data[server][users]

        with open("cooldown.json", "w") as file:
            json.dump(data, file, indent=4)

# In case u make a command that doesnt exist
@bot.event
async def on_command_error(ctx, error):
    if isinstance(error, commands.CommandNotFound):
        await ctx.reply("Command not found. This command either doesn't exist, or you spelled it wrong.")

# Purge
@bot.command()
async def purge(ctx, amount):
    if ctx.author.guild_permissions.manage_messages:
        try:
            await ctx.channel.purge(limit=int(amount) + 1)
        except ValueError:
            await ctx.reply("Please input a valid integer number or else I will fucking nuke your ass")

# help command
@bot.command()
async def help(ctx):
    cmd = str(ctx.message.content).removeprefix("$>help").removeprefix(" ")

    # general help
    if str(ctx.message.content).strip() == "$>help":
        if not ctx.guild is None:
            await ctx.reply("Please check your DMs for help message.")
        await ctx.author.send(
            "# **===  Help  ===**\n"
            "\n"
            "*Discamer : this bot is running on hopes and dreams. Do pretty much anything you're not supposed to and it won't work at all.*\n"
            "\n"
            "Use `$>help [command]` to get help for any of the following commands :\n"
            "**User commands :**\n"
            "`$>help sendAs`\n"
            "`$>help meme`\n"
            "\n"
            "**Admin commands** :\n"
            "`$>help setHook`\n"
            "`$>help setLogging`\n"
            "`$>help setMemes`"
        )

    # per-command help
    # sendAs
    if cmd == "sendAs":
        if not ctx.guild is None:
            await ctx.reply("Please check your DMs for help message.")
        await ctx.author.send(
            "# **===  sendAs  ===**\n"
            "\n"
            "Usage : `$>sendAs [username] | [content] | [noDelete] | [customPfp]`\n"
            "`username` : The username that will be sent as.\n"
            "`content` : The content of the message (text only)\n"
            "`noDelete` : \"true\" or \"false\" : true = your original message won't get deleted. Optional argumen.t\n"
            "`customPfp` : \"true\" or \"false\" : true = the first integration of your message will be used as profile picture. Optional argument.\n"
            "\n"
            "**====== Exemples : ======**\n"
            "\n"
            "```$>sendAs The Wind | Yo bro mb this one's one me```\n"
            "^^^^  The above command will send the message \"Yo bro mb this one's one me\" with the username \"The Wind\"\n"
            " \n"
            "```$>sendAs The Wind | Yo bro mb this one's one me | true```\n"
            "^^^^  The above command is pretty much the same as the previous one, except that this time it won't delete your original message.\n"
            "*Set it to anything else than \"true\" and it will still delete your message.*\n"
            "\n"
            "```$>sendAs The Wind | Yo bro mb this one's one me | true | true```\n"
            "^^^^  The above command is the same as the previous one, but this one will use whatever the first integration to your message is and use it as pfp.\n"
            "*If the first integration is not an image, nuclear explosion.*\n"
            "*If you send 2 messages in a row with the same username and that no other messages are sent in-between, they will share the same pfp no matter what. I can't do anything about it, that's how discord works.*"
        )
    # meme
    elif cmd == "meme":
        if not ctx.guild is None:
            await ctx.reply("Please check your DMs for help message.")
        await ctx.author.send(
            "# **===  meme  ===**\n"
            "\n"
            "Usage : `$>meme`\n"
            "\n"
            "Sends you a random meme.\n"
        )
    # setHook
    elif cmd == "setHook":
        if not ctx.guild is None:
            await ctx.reply("Please check your DMs for help message.")
        await ctx.author.send(
            "# **===  setHook  ===**\n"
            "\n"
            "Usage : `$>setHook [url]`\n"
            "`url` : webhook url\n"
            "\n"
            "Changes or sets this channel's webhook url (for the $>sendAs command)\n"
        )
    # setLogging
    elif cmd == "setLogging":
        if not ctx.guild is None:
            await ctx.reply("Please check your DMs for help message.")
        await ctx.author.send(
            "# **===  setLogging  ===**\n"
            "\n"
            "Usage : `$>setLogging`\n"
            "\n"
            "Sets the logging channel to current channel.\n"
        )
    # setMemes
    elif cmd == "setMemes":
        if not ctx.guild is None:
            await ctx.reply("Please check your DMs for help message.")
        await ctx.author.send(
            "# **===  setMemes  ===**\n"
            "\n"
            "Usage : `$>setMemes`\n"
            "\n"
            "Sets the faily  meme channel to current channel.\n"
        )

    ################### TEMPLATE
    # commandName
    # elif cmd == "commandName":
    #     if not ctx.guild is None:
    #         await ctx.reply("Please check your DMs for help message.")
    #     await ctx.author.send(
    #         "# **===  commandName  ===**\n"
    #         "\n"
    #         "Usage : `$>commandName [arg]`\n"
    #         "`arg` : description\n"
    #         "\n"
    #         "Other stuff here\n"
    #     )

    # else
    else:
        if cmd: 
            await ctx.reply(f"Unknown command : `{cmd}`")

# configure webhook
@bot.command()
async def setHook(ctx):
    if not ctx.author.guild_permissions.manage_webhooks:
        await ctx.reply("Nuh uh you don't have the perms to do that chucklenuts")
    else:
        url = ctx.message.content.removeprefix("$>setHook ").strip()

        with open("saved.json", "r") as file:
            data = json.load(file)

        serverID = str(ctx.guild.id)
        channelID = str(ctx.channel.id)

        if serverID not in data:
            data[serverID] = {}

        if channelID not in data[serverID]["channels"]:
            data[serverID]["channels"][channelID] = {}

        data[serverID]["channels"][channelID]["url"] = url 

        with open("saved.json", "w") as file:
            json.dump(data, file, indent=4)

        await ctx.reply("Successfully changed webhook URL for this channel.")

    await ctx.message.delete()

# set logging channel
@bot.command()
async def setLogging(ctx):
    if ctx.author.name == "yoyoxpo903":
        with open("saved.json", "r") as file:
            data = json.load(file)

        data[str(ctx.guild.id)]["logging_channel"] = str(ctx.channel.id)

        with open("saved.json", "w") as file:
            json.dump(data, file, indent=4)

        await ctx.message.reply("Changed logging channel succesfully.")

# send as
@bot.command()
async def sendAs(ctx):
    guildIdString = str(ctx.guild.id)
    userIdString = str(ctx.author.id)

    # Verify cooldown
    with open("cooldown.json", "r") as file:
        cooldown_data = json.load(file)

    if guildIdString not in cooldown_data:
        cooldown_data[guildIdString] = {}

    if userIdString in cooldown_data[guildIdString]:
        await ctx.reply(f"<@{ctx.author.id}> you are on cooldown, please wait a little bit.")
        return

    # get args
    webhook_data = {}

    ALL_ARGS = str(ctx.message.content).removeprefix("$>sendAs ").split("|")
    while "" in ALL_ARGS:
        ALL_ARGS.remove("")

    webhook_data["username"] = ALL_ARGS[0]
    webhook_data["content"] = ALL_ARGS[1]
    no_delete = ""

    if len(ALL_ARGS) > 2:
        no_delete = str(ALL_ARGS[2]).lower().strip()
    if len(ALL_ARGS) > 3:
        pfp = ctx.message.attachments[0]
        webhook_data["avatar_url"] = pfp.url

    # webhook stuff
    with open("saved.json", "r") as file:
        hook_data = json.load(file)
    WEBHOOK_URL = hook_data[guildIdString]["channels"][str(ctx.channel.id)]["url"]
    requests.post(WEBHOOK_URL, json=webhook_data)

    # Put user on cooldown
    cooldown_data[guildIdString][userIdString] = 5

    with open("cooldown.json", "w") as file:
        json.dump(cooldown_data, file, indent=4)

    # log
    if no_delete == "true":
        DoDelete = "False"
    else:
        DoDelete = "True"
    channel = bot.get_channel(
        int(hook_data[guildIdString]["logging_channel"])
    )
    if channel:
        await channel.send(
            "**----------**\n"
            f"**User : ** <@{ctx.author.id}>\n"
            f"**Channel : ** <#{ctx.channel.id}>\n"
            f"**Delete original message : **{DoDelete}\n"
            f"**Sent as : ** {webhook_data['username']}\n"
            f"**Content : ** {webhook_data['content']}\n"
            f"**Pfp URL : ** {webhook_data.get('avatar_url', 'None')}\n"
            "**----------**", 
            allowed_mentions=discord.AllowedMentions.none()
        )

    # Delete or not delete
    if no_delete != "true":
        await ctx.message.delete()

# set channel for daily meme
@bot.command()
async def setMemes(ctx):
    if not ctx.author.name == "yoyoxpo903": 
        await ctx.reply("Nuh uh no perms chucklenuts")
    else: 
        with open("saved.json", "r") as file:
            data = json.load(file)
        data[str(ctx.guild.id)]["memes_channel"] = str(ctx.channel.id)
        with open("saved.json", "w") as file:
            json.dump(data, file, indent=4)
        await ctx.reply("Succesfully changed memez channel")
        await ctx.message.delete()

# send meme of the day
@tasks.loop(seconds=1)
async def memezTimer():
    with open("saved.json", "r") as file:
        data = json.load(file)
    for item in data:
        if "memez_timer" in data[item]:
            data[item]["memez_timer"] += 1
            if data[item]["memez_timer"] >= 86400:
                data[item]["memez_timer"] = 0
                channel = bot.get_channel( int(data[item]["memes_channel"]))
                if os.name == "nt":
                    folder = str(os.path.abspath(__file__).removesuffix("\\main.py") + "\\memes")
                    meme = folder + "\\" + random.choice(os.listdir(folder))
                else:
                    folder = str(os.path.abspath(__file__).removesuffix("/main.py") + "/memes")
                    meme = folder + "/" + random.choice(os.listdir(folder))
                await channel.send("Meme of the day :D ", file=discord.File(meme))
        else:
            data[item]["memez_timer"] = 0
    with open("saved.json", "w") as file:
        json.dump(data, file, indent=4)

# send meme command 
@bot.command()
async def meme(ctx):
    if os.name == "nt":
        folder = str(os.path.abspath(__file__).removesuffix("\\main.py") + "\\memes")
        meme = folder + "\\" + random.choice(os.listdir(folder))
    else:
        folder = str(os.path.abspath(__file__).removesuffix("/main.py") + "/memes")
        meme = folder + "/" + random.choice(os.listdir(folder))
    await ctx.reply(file=discord.File(meme))

# on message sent
@bot.event
async def on_message(ctx):
    # random ragebait
    nb = random.randint(1, 200)
    if nb == 1:
        if os.name == "nt":
            folder = str(os.path.abspath(__file__).removesuffix("\\main.py") + "\\media")
            meme = folder + "\\ragebait.jpg"
        else:
            folder = str(os.path.abspath(__file__).removesuffix("/main.py") + "/media")
            meme = folder + "/ragebait.jpg"
        nb2 = random.randint(1,3)
        if nb2 == 1:
            await ctx.reply(file=discord.File(meme))
        elif nb2 == 2:
            await ctx.reply("No.")
        elif nb2 == 3:
            await ctx.reply("Womp Womp")

    # reply to self
    msg = ""
    if ctx.reference and ctx.reference.message_id:
        msg = await ctx.channel.fetch_message(ctx.reference.message_id)

    if msg and msg.author.id == 1348357876430934067 and msg.content != "Hello, I am yu":
        await ctx.reply("Hello, I am yu")

    # anti nuclear explosion or smtng idfk
    await bot.process_commands(ctx)

# When bot is ready
@bot.event
async def on_ready():
    # sync commands
    bot.tree.clear_commands(guild=None)
    await bot.tree.sync()
    # start loops
    startCooldown.start()
    memezTimer.start()
    # say hello
    print(f"\033[1;49;31m> Succesfully started bot as \033[34m{bot.user} \033[1;49;31m! <\033[40m")

# start bot
with open("token.json") as file:
    data = json.load(file)
    TOKEN = data["token"]

bot.run(TOKEN)
