import discord
import requests
import json
import random
import os
import time
from discord.ext import commands, tasks
from PIL import Image

intents = discord.Intents.default ( )
intents.message_content = True

bot = commands.Bot(
    command_prefix="$>",
    intents=intents,
    help_command=None
)

timer_start = time.perf_counter ( )
timer_connect = None
timer_started = None

# admin users ID (can use admin commands)
ADMINS = [
    1109722931774357528,
    1400554243508797641,
    1348357876430934067,
    1564211285112131586,
    1557144655861129217
]

# bot id (to get after bot.run (  ) )
botId = 0

# detect if yes or no bot can send messages
def canSendMsg ( ctx: commands.Context ) :
    if ctx.bot_permissions.send_messages:
        return True
    else:
        return False

# cooldown (that we must define before the "when bot is ready")
@tasks.loop ( seconds=1)
async def startCooldown (  ) :
    with open ( "cooldown.json", "r") as file:
        data = json.load ( file)

    for server in data:
        for users in list ( data[server] ) :
            if data[server][users] > 0: data[server][users] -= 1
            if data[server][users] <= 0: del data[server][users]

        with open ( "cooldown.json", "w") as file:
            json.dump ( data, file, indent=4)

# when command doesnt exist
@bot.event
async def on_command_error ( ctx: commands.Context, error ) :
    pass

# Purge
@bot.command ( )
async def purge ( ctx: commands.Context, amount ) :
    if not ctx.bot_permissions.manage_messages or not ctx.author.id in ADMINS: 
        if canSendMsg ( ctx ) :
            await ctx.reply ( "I am missing permitions for that!")
    if ctx.author.guild_permissions.manage_messages:
        try:
            await ctx.channel.purge ( limit=int ( amount) + 1)
        except ValueError:
            if canSendMsg ( ctx ) :
                await ctx.reply ( "Please input a valid integer number or else I will fucking nuke your ass")

# help command
@bot.command ( )
async def help ( ctx: commands.Context ) :
if (not canSendMsg(ctx)) and (not ctx.guild is None): return
    cmd = str(ctx.message.content).removeprefix("$>help").removeprefix(" ")

    # general help
    if str(ctx.message.content).strip() == "$>help":
        if not ctx.guild is None:
            await ctx.reply("Please check your DMs for help message.")
        await ctx.author.send(
            "# **===  Help  ===**\n"
            "\n"
            "**Use `$>help [command]` to get help for any of the following commands :**\n"
            "**User commands :**\n"
            "`$>help sendAs`\n"
            "`$>help meme`\n"
            "`$>help to144p`\n"
            "`$>help dig`"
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
    # to144p
    elif cmd == "to144p":
        if not ctx.guild is None:
            await ctx.reply("Please check your DMs for help message.")
        await ctx.author.send(
            "# **===  to144p  ===**\n"
            "\n"
            "Usage : `$>to144p`\n"
            "\n"
            "Use command alongside sending an image to turn that image 144p.\n"
            "Great for memes."
        )
    # dig
    elif cmd == "dig":
        if not ctx.guild is None:
            await ctx.reply("Please check your DMs for help message.")
        await ctx.author.send(
            "# **===  dig  ===**\n"
            "\n"
            "Usage : `$>dig`\n"
            "\n"
            "Dig some money with a small cooldown.\n"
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

# admin help command
@bot.command ( )
async def adminhelp ( ctx: commands.Context ) :
    if (not ctx.author.id in ADMINS) and (not ctx.guild is None ) : return
    if (not canSendMsg ( ctx ) ) and (not ctx.guild is None ) : return

    cmd = str ( ctx.message.content ) .removeprefix ( "$>adminhelp" ) .removeprefix ( " ")

    # general help
    if str ( ctx.message.content ) .strip ( ) == "$>adminhelp" and (not ctx.guild is None ) :
        await ctx.reply ( "Admin help message sent in your DMs.")
    if not cmd:
        await ctx.author.send(
            "# **===== Admin Help =====**\n"
            "**Use `$>adminhelp [command]` to get help for any of the following commands :**\n"
            "\n"
            "`$>adminhelp setHook`\n"
            "`$>adminhelp setLogging`\n"
            "`$>adminhelp setMemes`\n"
            "`$>adminhelp setDowntime`\n"
            "\n"
            "[Economy related stuff]:\n"
            "`$>adminhelp eco_give`\n"
            "`$>adminhelp eco_rm`\n"
            "`$>adminhelp eco_set`"
        )

    # setHook
    elif cmd == "setHook":
        if not ctx.guild is None:
            await ctx.reply ( "Please check your DMs for help message.")
        await ctx.author.send(
            "# **===  setHook  ===**\n"
            "\n"
            "Usage : `$>setHook [urm]`\n"
            "`url` : webhook url\n"
            "\n"
            "Sets a webhook for current channel.\n"
            "This is for the `sendAs` command."
        )

    # setLogging
    elif cmd == "setLogging":
        if not ctx.guild is None:
            await ctx.reply ( "Please check your DMs for help message.")
        await ctx.author.send(
            "# **===  setLogging  ===**\n"
            "\n"
            "Usage : `$>setLogging`\n"
            "\n"
            "Sets logging channel to current channel."
        )
        
    # setMemes
    elif cmd == "setMemes":
        if not ctx.guild is None:
            await ctx.reply ( "Please check your DMs for help message.")
        await ctx.author.send(
            "# **===  setMemes  ===**\n"
            "\n"
            "Usage : `$>setMemes`\n"
            "\n"
            "Sets current channel as the channel that will recieve daily memes\n"
        )
       
    # setDowntime
    elif cmd == "setDowntime":
        if not ctx.guild is None:
            await ctx.reply ( "Please check your DMs for help message.")
      await ctx.author.send(
            "# **===  setDowntime  ===**\n"
            "\n"
            "Usage : `$>setDowntime`\n"
            "\n"
            "Marks current channel as the channel that will recieve uptime and downtime messages\n"
     )
  
    # eco_give
    elif cmd == "eco_give":
        if not ctx.guild is None:
            await ctx.reply ( "Please check your DMs for help message.")
      await ctx.author.send(
            "# **===  eco_give  ===**\n"
            "\n"
            "Usage : `$>eco_give [user] [amount]`\n"
            "`user` : ping of the person you want"
            "`amount` : amount\n"
            "\n"
            "give money to selected user\n"
     )
        
    # eco_rm
    elif cmd == "eco_rm":
        if not ctx.guild is None:
            await ctx.reply ( "Please check your DMs for help message.")
      await ctx.author.send(
            "# **===  eco_rm  ===**\n"
            "\n"
            "Usage : `$>eco_rm [user] [amount]`\n"
            "`user` : ping of the person you want"
            "`amount` : amount\n"
            "\n"
            "removes money from selected user\n"
     )

    # eco_set
    elif cmd == "eco_set":
        if not ctx.guild is None:
            await ctx.reply ( "Please check your DMs for help message.")
      await ctx.author.send(
            "# **===  eco_set  ===**\n"
            "\n"
            "Usage : `$>eco_set [user] [amount]`\n"
            "`user` : ping of the person you want"
            "`amount` : amount\n"
            "\n"
            "sets balance of money of selected user\n"
     )
   
    ################### TEMPLATE
    # commandName
    # elif cmd == "commandName":
    #     if not ctx.guild is None:
    #         await ctx.reply ( "Please check your DMs for help message.")
    #     await ctx.author.send(
    #         "# **===  commandName  ===**\n"
    #         "\n"
    #         "Usage : `$>commandName [arg]`\n"
    #         "`arg` : description\n"
    #         "\n"
    #         "Other stuff here\n"
    #     )

# configure webhook
@bot.command ( )
async def setHook ( ctx: commands.Context ) :
    if not ctx.author.guild_permissions.manage_webhooks or not ctx.author.id in ADMINS:
        if canSendMsg ( ctx ) :
            await ctx.reply ( "Nuh uh you don't have the perms to do that chucklenuts")
    else:
        url = ctx.message.content.removeprefix ( "$>setHook " ) .strip ( )

        with open ( "saved.json", "r") as file:
            data = json.load ( file)

        serverID = str ( ctx.guild.id)
        channelID = str ( ctx.channel.id)

        if serverID not in data:
            data[serverID] = {}

        if channelID not in data[serverID]["channels"]:
            data[serverID]["channels"][channelID] = {}

        data[serverID]["channels"][channelID]["url"] = url 

        with open ( "saved.json", "w") as file:
            json.dump ( data, file, indent=4)

        if canSendMsg ( ctx ) :
            await ctx.reply ( "Successfully changed webhook URL for this channel.")

# set logging channel
@bot.command ( )
async def setLogging ( ctx: commands.Context ) :
    if ctx.author.id in ADMINS:
        with open ( "saved.json", "r") as file:
            data = json.load ( file)

        data[str ( ctx.guild.id ) ]["logging_channel"] = str ( ctx.channel.id)

        with open ( "saved.json", "w") as file:
            json.dump ( data, file, indent=4)

        if canSendMsg ( ctx ) :
            await ctx.message.reply ( "Changed logging channel succesfully.")

# send as
@bot.command ( )
async def sendAs ( ctx: commands.Context ) :
    guildIdString = str ( ctx.guild.id)
    userIdString = str ( ctx.author.id)

    # Verify cooldown
    with open ( "cooldown.json", "r") as file:
        cooldown_data = json.load ( file)

    if guildIdString not in cooldown_data:
        cooldown_data[guildIdString] = {}

    if userIdString in cooldown_data[guildIdString] and canSendMsg ( ctx ) :
        await ctx.reply ( f"<@{ctx.author.id}> you are on cooldown, please wait a little bit.")
        return

    # get args
    webhook_data = {}

    ALL_ARGS = str ( ctx.message.content ) .removeprefix ( "$>sendAs " ) .split ( "|")
    while "" in ALL_ARGS:
        ALL_ARGS.remove ( "")

    webhook_data["username"] = ALL_ARGS[0]
    webhook_data["content"] = ALL_ARGS[1]
    no_delete = ""

    if len ( ALL_ARGS) > 2:
        no_delete = str ( ALL_ARGS[2] ) .lower (  ) .strip ( )
    if len ( ALL_ARGS) > 3:
        pfp = ctx.message.attachments[0]
        webhook_data["avatar_url"] = pfp.url

    # webhook stuff
    with open ( "saved.json", "r") as file:
        hook_data = json.load ( file)
    WEBHOOK_URL = hook_data[guildIdString]["channels"][str ( ctx.channel.id ) ]["url"]
    requests.post ( WEBHOOK_URL, json=webhook_data)

    # Put user on cooldown
    cooldown_data[guildIdString][userIdString] = 5

    with open ( "cooldown.json", "w") as file:
        json.dump ( cooldown_data, file, indent=4)

    # log
    if no_delete == "true":
        DoDelete = "False"
    else:
        DoDelete = "True"
    channel = bot.get_channel(
        int ( hook_data[guildIdString]["logging_channel"])
    )
    if channel:
        await channel.send(
            "**----------**\n"
            f"**User : ** <@{ctx.author.id}>\n"
            f"**Channel : ** <#{ctx.channel.id}>\n"
            f"**Delete original message : **{DoDelete}\n"
            f"**Sent as : ** {webhook_data['username']}\n"
            f"**Content : ** {webhook_data['content']}\n"
            f"**Pfp URL : ** {webhook_data.get ( 'avatar_url', 'None' ) }\n"
            "**----------**", 
            allowed_mentions=discord.AllowedMentions.none ( )
        )

    # Delete or not delete
    if no_delete != "true":
        await ctx.message.delete ( )

# set channel for daily meme
@bot.command ( )
async def setMemes ( ctx: commands.Context ) :
    if not ctx.author.id in ADMINS: 
        if canSendMsg ( ctx ) :
            await ctx.reply ( "Nuh uh no perms chucklenuts")
    else: 
        with open ( "saved.json", "r") as file:
            data = json.load ( file)
        data[str ( ctx.guild.id ) ]["memes_channel"] = str ( ctx.channel.id)
        with open ( "saved.json", "w") as file:
            json.dump ( data, file, indent=4)
        if canSendMsg ( ctx ) :
            await ctx.reply ( "Succesfully changed memez channel")

# set channel for uptime/downtime stuff
@bot.command ( )
async def setDowntime ( ctx: commands.Context ) :
    if not ctx.author.id in ADMINS and canSendMsg ( ctx ) :
        await ctx.reply ( "Nuh uh no perms buddy!")
    else:
        with open ( "saved.json", "r") as file:
            data = json.load ( file)
        server = str ( ctx.guild.id)
        channel = str ( ctx.channel.id)
        data[server]["uptime_channel"] = channel
        with open ( "saved.json", "w") as file:
            json.dump ( data, file, indent=4)
        if canSendMsg ( ctx ) :
            await ctx.reply ( "Succesfully changed channel.")

# send meme of the day
@tasks.loop ( seconds=1)
async def memezTimer (  ) :
    try:
        with open ( "saved.json", "r") as file:
            data = json.load ( file)
        for item in data:
            if "memez_timer" in data[item]:
                data[item]["memez_timer"] += 1
                if data[item]["memez_timer"] >= 86400:
                    data[item]["memez_timer"] = 0
                    channel = bot.get_channel( int ( data[item]["memes_channel"] ) )
                    if os.name == "nt":
                        folder = str ( os.path.abspath ( __file__ ) .removesuffix ( "\\main.py") + "\\memes")
                        meme = folder + "\\" + random.choice ( os.listdir ( folder ) )
                    else:
                        folder = str ( os.path.abspath ( __file__ ) .removesuffix ( "/main.py") + "/memes")
                        meme = folder + "/" + random.choice ( os.listdir ( folder ) )
                    await channel.send ( "Meme of the day :D ", file=discord.File ( meme ) )
            else:
                data[item]["memez_timer"] = 0
        with open ( "saved.json", "w") as file:
            json.dump ( data, file, indent=4)
    except KeyError:
        pass

# send meme command 
@bot.command ( )
async def meme ( ctx: commands.Context ) :
    if not canSendMsg ( ctx ) : return
    if os.name == "nt":
        folder = str ( os.path.abspath ( __file__ ) .removesuffix ( "\\main.py") + "\\memes")
        meme = folder + "\\" + random.choice ( os.listdir ( folder ) )
    else:
        folder = str ( os.path.abspath ( __file__ ) .removesuffix ( "/main.py") + "/memes")
        meme = folder + "/" + random.choice ( os.listdir ( folder ) )
    await ctx.reply ( file=discord.File ( meme ) )

# 144p
@bot.command ( )
async def to144p ( ctx: commands.Context ) :
    if not canSendMsg ( ctx ) : return
    if not ctx.message.attachments:
        await ctx.reply ( "Error : no valid attachement found.")
        return
    # variables n stuff
    server = str ( ctx.guild.id)
    os.makedirs ( os.path.join ( "usersMedia", server ) , exist_ok=True)
    attachment = ctx.message.attachments[0]
    infile = os.path.join ( "usersMedia", server, attachment.filename)
    await attachment.save ( infile)
    fileName = os.path.splitext ( os.path.basename ( infile )  ) [0]
    outfile = os.path.join ( "usersMedia", server, fileName + "_output.png")
    outfile2 = os.path.join ( "usersMedia", server, fileName + "_output2.png")
    # edit image
    if infile != outfile:
        try:
            # open image
            im = Image.open ( infile ) .convert ( "RGB")
            # get W/H 
            w1, h1 = im.size
            ratio = (w1/h1)
            if w1 > h1:
                sW = 256
                sH = int ( 256 / ratio)
            else:
                sH = 144
                sW = int ( 144 * ratio)
            # 144p
            im1 = im.resize (  ( sW, sH ) , Image.Resampling.LANCZOS)
            im1.save ( outfile, "PNG")
            # back to the origins
            im2 = Image.open ( outfile)
            im3 = im2.resize (  ( w1, h1 ) , Image.Resampling.BILINEAR)
            im3.save ( outfile2, "PNG")
            # send
            file = discord.File ( outfile2)
            await ctx.reply ( "Succesfully downgraded image resolution.", file=file)
        except Exception as ex:
            await ctx.reply ( f"Failed to create image. Error code : {ex}")

        # delete images 
        finally:
            if os.path.exists ( infile ) :
                os.remove ( infile)
            if os.path.exists ( outfile ) :
                os.remove ( outfile)
            if os.path.exists ( outfile2 ) :
                os.remove ( outfile2)

################# ECONOMY : BUY, SELL, OBTAIN, USE
# main class
class Economy:
    def __init__ ( self ) :
        with open ( "economy.json", "r") as file:
            self.global_economy = json.load ( file)

    # add money
    def add ( self, server, User, amount ) :
        # load money
        with open ( "economy.json", "r") as file:
            self.global_economy = json.load ( file)

        # create user variable
        user = str ( User ) .removeprefix ( "<@" ) .removesuffix ( ">")

        # add server if needed
        if str ( server) not in self.global_economy:
            self.global_economy[str ( server ) ] = {}

        # add "coins" if needed
        if "coins" not in self.global_economy[str ( server ) ]:
            self.global_economy[str ( server ) ]["coins"] = {}

        # add user if needed
        if user not in self.global_economy[str ( server ) ]["coins"]:
            self.global_economy[str ( server ) ]["coins"][user] = 0

        # add money to user
        self.global_economy[str ( server ) ]["coins"][user] += int ( amount)

        # save
        with open ( "economy.json", "w") as file:
            json.dump ( self.global_economy, file, indent=4)

    # charge money
    def charge ( self, server, User, amount ) :
        # load money
        with open ( "economy.json", "r") as file:
            self.global_economy = json.load ( file)

        # create user variable
        user = str ( User ) .removeprefix ( "<@" ) .removesuffix ( ">")

        # add server if needed
        if str ( server) not in self.global_economy:
            self.global_economy[str ( server ) ] = {}

        # add "coins" if needed
        if "coins" not in self.global_economy[str ( server ) ]:
            self.global_economy[str ( server ) ]["coins"] = {}

        # add user if needed
        if user not in self.global_economy[str ( server ) ]["coins"]:
            self.global_economy[str ( server ) ]["coins"][user] = 0

        # add money to user
        self.global_economy[str ( server ) ]["coins"][user] -= int ( amount)

        # save
        with open ( "economy.json", "w") as file:
            json.dump ( self.global_economy, file, indent=4)

    # set money
    def set ( self, server, User, amount ) :
        # load money
        with open ( "economy.json", "r") as file:
            self.global_economy = json.load ( file)

        # create user variable
        user = str ( User ) .removeprefix ( "<@" ) .removesuffix ( ">")

        # add server if needed
        if str ( server) not in self.global_economy:
            self.global_economy[str ( server ) ] = {}

        # add "coins" if needed
        if "coins" not in self.global_economy[str ( server ) ]:
            self.global_economy[str ( server ) ]["coins"] = {}

        # add user if needed
        if user not in self.global_economy[str ( server ) ]["coins"] :
            self.global_economy[str ( server ) ]["coins"] [user] = 0

        # add money to user
        sel