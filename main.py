import discord
lazy import requests
lazy import json
lazy import random
import os
import time
from discord.ext import commands, tasks
lazy from PIL import Image

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(
    command_prefix="$>",
    intents=intents,
    help_command=None
)

timer_start = time.perf_counter()
timer_connect = None
timer_started = None

# admin users IDs (can use admin commands)
ADMINS = [
    1109722931774357528,
    1400554243508797641,
    1348357876430934067,
    1564211285112131586,
    1557144655861129217
]

# bot IDs
botIds = {
    "main": 1348357876430934067,
    "test": 1564211285112131586
}

# Buttons for messages
class MsgButtons:
    # auto miners buttons
    class auto_miners(discord.ui.View):
        def __init__(self, user):
            super().__init__(timeout=60)
            self.uid = int(str(user).removeprefix("<@").removesuffix(">"))

        @discord.ui.button(label="Hire miners", style=discord.ButtonStyle.primary)
        async def btn_buy(self, interaction: discord.Interaction, button: discord.ui.Button):
            if not interaction.user.id == self.uid:
                await interaction.response.defer()
            else:
                view = MsgButtons.auto_miners_hire(self.uid)
                await interaction.response.send_message(f"# Choose how many workers you want to hire :\n<@{interaction.user.id}>\n**Current : 1**\n**Price : {autominers.getPrice(int(interaction.guild.id), self.uid, 1)}**", view=view)

    class auto_miners_hire(discord.ui.View):
        def __init__(self, user):
            super().__init__(timeout=60)
            self.amount = 1
            self.uid = user
            self.finished = False

        @discord.ui.button(label="+1", style=discord.ButtonStyle.primary)
        async def btn_plus_1(self, interaction: discord.Interaction, button: discord.ui.Button):
            if not interaction.user.id == self.uid or self.finished:
                await interaction.response.defer()
                return
            self.amount += 1
            await interaction.response.edit_message(content=f"# Choose how many workers you want to hire :\n<@{interaction.user.id}>\n**Current : {self.amount}**\n**Price: {autominers.getPrice(int(interaction.guild.id), self.uid, self.amount)}**")

        @discord.ui.button(label="+5", style=discord.ButtonStyle.primary)
        async def btn_plus_5(self, interaction: discord.Interaction, button: discord.ui.Button):
            if not interaction.user.id == self.uid or self.finished:
                await interaction.response.defer()
                return
            self.amount += 5
            await interaction.response.edit_message(content=f"# Choose how many workers you want to hire :\n<@{interaction.user.id}>\n**Current : {self.amount}**\n**Price: {autominers.getPrice(int(interaction.guild.id), self.uid, self.amount)}**")

        @discord.ui.button(label="+10", style=discord.ButtonStyle.primary)
        async def btn_plus_10(self, interaction: discord.Interaction, button: discord.ui.Button):
            if not interaction.user.id == self.uid or self.finished:
                await interaction.response.defer()
                return
            self.amount += 10
            await interaction.response.edit_message(content=f"# Choose how many workers you want to hire :\n<@{interaction.user.id}>\n**Current : {self.amount}**\n**Price: {autominers.getPrice(int(interaction.guild.id), self.uid, self.amount)}**")

        @discord.ui.button(label="-1", style=discord.ButtonStyle.secondary)
        async def btn_minus_1(self, interaction: discord.Interaction, button: discord.ui.Button):
            if not interaction.user.id == self.uid or self.finished:
                await interaction.response.defer()
                return
            if self.amount - 1 <= 0:
                await interaction.response.defer()
            else:
                self.amount -= 1
                await interaction.response.edit_message(content=f"# Choose how many workers you want to hire :\n<@{interaction.user.id}>\n**Current : {self.amount}**\n**Price: {autominers.getPrice(int(interaction.guild.id), self.uid, self.amount)}**")

        @discord.ui.button(label="-5", style=discord.ButtonStyle.secondary)
        async def btn_minus_5(self, interaction: discord.Interaction, button: discord.ui.Button):
            if not interaction.user.id == self.uid or self.finished:
                await interaction.response.defer()
                return
            if self.amount - 5 <= 0: 
                await interaction.response.defer()
            else:
                self.amount -= 5
                await interaction.response.edit_message(content=f"# Choose how many workers you want to hire :\n<@{interaction.user.id}>\n**Current : {self.amount}**\n**Price: {autominers.getPrice(int(interaction.guild.id), self.uid, self.amount)}**")

        @discord.ui.button(label="-10", style=discord.ButtonStyle.secondary)
        async def btn_minus_10(self, interaction: discord.Interaction, button: discord.ui.Button):
            if not interaction.user.id == self.uid or self.finished:
                await interaction.response.defer()
                return
            if self.amount - 10 <= 0:
                await interaction.response.defer()
            else:
                self.amount -= 10
                await interaction.response.edit_message(content=f"# Choose how many workers you want to hire :\n<@{interaction.user.id}>\n**Current : {self.amount}**\n**Price: {autominers.getPrice(int(interaction.guild.id), self.uid, self.amount)}**")

        @discord.ui.button(label="Confirm", style=discord.ButtonStyle.success)
        async def btn_confirm(self, interaction: discord.Interaction, button: discord.ui.Button):
            if not interaction.user.id == self.uid or self.finished:
                await interaction.response.defer()
                return
            s = str(interaction.guild.id)
            u = interaction.user.id
            if economy.get_balance(s, u) < autominers.getPrice(s,u, self.amount):
                # if too poor
                await interaction.response.send_message(content=f"**You don't have enough money for that <@{interaction.user.id}> !**\nNeeds **{autominers.getPrice(s,u, self.amount)} coins**\nYou have : **{economy.get_balance(s, u)} coins**")
            else:
                # if NOT too poor
                price = autominers.getPrice(s,u, self.amount)
                economy.charge(s,u, price)
                autominers.buy(str(interaction.guild.id), str(interaction.user.id), int(self.amount))
                await interaction.response.send_message(content=f"**Succesfully hired {self.amount} miners <@{interaction.user.id}> !**\nYou got charged **{price} coins**")
            self.finished = True

    class no_daily_remind(discord.ui.View):
        def __init__(self):
            super().__init__(timeout=6000)

        @discord.ui.button(label="Turn off daily reminder", style=discord.ButtonStyle.danger)
        async def btn_plus_1(self, interaction: discord.Interaction, button: discord.ui.Button):
            uid = str(interaction.user.id)
            await interaction.response.send_message("Understood! Toggle back with `$>dailyremind`")
            # save
            with open("autominers_remind.json", "r") as file:
                data = json.load(file)
            data[uid] = True
            with open("autominers_remind.json", "w") as file:
                json.dump(data, file, indent=4)

# economy class
class Economy:
    def __init__(self):
        with open("economy.json", "r") as file:
            self.global_economy = json.load(file)

    def add(self, server, User, amount):
        # load money
        with open("economy.json", "r") as file:
            self.global_economy = json.load(file)

        # create user variable
        user = str(User).removeprefix("<@").removesuffix(">")

        # add server if needed
        if str(server) not in self.global_economy:
            self.global_economy[str(server)] = {}

        # add "coins" if needed
        if "coins" not in self.global_economy[str(server)]:
            self.global_economy[str(server)]["coins"] = {}

        # add user if needed
        if user not in self.global_economy[str(server)]["coins"]:
            self.global_economy[str(server)]["coins"][user] = 0

        # add money to user
        self.global_economy[str(server)]["coins"][user] += int(amount)

        # save
        with open("economy.json", "w") as file:
            json.dump(self.global_economy, file, indent=4)

    def charge(self, server, User, amount):
        # load money
        with open("economy.json", "r") as file:
            self.global_economy = json.load(file)

        # create user variable
        user = str(User).removeprefix("<@").removesuffix(">")

        # add server if needed
        if str(server) not in self.global_economy:
            self.global_economy[str(server)] = {}

        # add "coins" if needed
        if "coins" not in self.global_economy[str(server)]:
            self.global_economy[str(server)]["coins"] = {}

        # add user if needed
        if user not in self.global_economy[str(server)]["coins"]:
            self.global_economy[str(server)]["coins"][user] = 0

        # add money to user
        self.global_economy[str(server)]["coins"][user] -= int(amount)

        # save
        with open("economy.json", "w") as file:
            json.dump(self.global_economy, file, indent=4)

    def set(self, server, User, amount):
        # load money
        with open("economy.json", "r") as file:
            self.global_economy = json.load(file)

        # create user variable
        user = str(User).removeprefix("<@").removesuffix(">")

        # add server if needed
        if str(server) not in self.global_economy:
            self.global_economy[str(server)] = {}

        # add "coins" if needed
        if "coins" not in self.global_economy[str(server)]:
            self.global_economy[str(server)]["coins"] = {}

        # add user if needed
        if user not in self.global_economy[str(server)]["coins"] :
            self.global_economy[str(server)]["coins"] [user] = 0

        # add money to user
        self.global_economy[str(server)]["coins"] [user] = int(amount)

        # save
        with open("economy.json", "w") as file:
            json.dump(self.global_economy, file, indent=4)

    def get_balance(self, server, User):
        # load money
        with open("economy.json", "r") as file:
            self.global_economy = json.load(file)

        # user
        user = str(User).removeprefix("<@").removesuffix(">")

        # if user is broke 
        if not str(server) in self.global_economy: return 0
        if not "coins" in self.global_economy[str(server)]: return 0
        if not user in self.global_economy[str(server)]["coins"] : return 0

        # if user is NOT broke
        return self.global_economy[str(server)]["coins"][user]

economy = Economy()

# inventory class
class Inventory:
    def __init__(self):
        with open("miners.json", "r") as file:
            self.global_inventories = json.load(file)

        with open("c/items.json", "r") as file:
            self.items = json.load(file)

    def setup(self, ctx: commands.Context, user, item):
        serv = str(ctx.guild.id)
        user = str(user).strip().removeprefix("<@").removesuffix(">")
        if serv not in self.global_inventories:
            self.global_inventories[serv] = {}
        if user not in self.global_inventories[serv]:
            self.global_inventories[serv][user] = {}
        if item not in self.global_inventories[serv][user]:
            self.global_inventories[serv][user][item] = 0

    def setup_alt(self, serv, user, item):
        serv = str(serv)
        user = str(user)
        if serv not in self.global_inventories:
            self.global_inventories[serv] = {}
        if user not in self.global_inventories[serv]:
            self.global_inventories[serv][user] = {}
        if item not in self.global_inventories[serv][user]:
            self.global_inventories[serv][user][item] = 0

    def reload(self):
        with open("inv.json", "r") as file:
            self.global_inventories = json.load(file)
    def save(self):
        with open("inv.json", "w") as file:
            json.dump(self.global_inventories, file, indent=4)

    def itemExists(self, item: str):
        self.reload()
        item = str(item)
        if not item in self.items:
            return  False
        else:
            return True

    def getItemAmount(self, ctx: commands.Context, user, item):
        self.reload()
        if not self.itemExists(item):
            return
        
        serv = str(ctx.guild.id)
        user = str(user).strip().removeprefix("<@").removesuffix(">")

        if serv not in self.global_inventories:
            return 0
        if user not in self.global_inventories[serv]:
            return 0
        if item not in self.global_inventories[serv][user]:
            return 0

        return self.global_inventories[serv][user][item]

    def give(self, ctx: commands.Context, user, item: str, amount: int):
         self.reload()
         # make sure the item exists
         if not self.itemExists(item):
            print("Error : tried to give an unknown item : " + item)
            return
         serv = str(ctx.guild.id)
         user = str(user).strip().removeprefix("<@").removesuffix(">")
         # make sure everything exists to avoid errors
         self.setup(ctx, user, item)
         # then, give item
         self.global_inventories[serv][user][item] += int(amount)
         # and save
         self.save()

    def give_alt(self, serv, user, item: str, amount: int):
        self.reload()
        serv = str(serv)
        user = str(user)
        # make sure the item exists
        if not self.itemExists(item):
            print("Error : tried to give an unknown item : " + item)
            return
        # anti shitdecidestobreak
        self.setup_alt(serv, user, item)
        # then, give item
        self.global_inventories[serv][user][item] += int(amount)
        # and save
        self.save()

    def remove(self, ctx: commands.Context, user, item: str, amount: int):
        self.reload()
        # make sure the item exists
        if not self.itemExists(item):
            return

        # make sure the user has enough
        if int(amount) > int(self.getItemAmount(ctx, user, item)):
            return

        serv = str(ctx.guild.id)
        user = str(user).strip().removeprefix("<@").removesuffix(">")

        # make sure everything exists to avoid errors
        self.setup(ctx, user, item)

        # then, remove item
        self.global_inventories[serv][user][item] -= int(amount)
        # and save
        self.save()

    def itemsDisplay(self, item):
        if not self.itemExists(item): return

        if bot.user.id == botIds["main"]:
            emoji = self.items[item]["emoji"]["main"]
        else:
            emoji = self.items[item]["emoji"]["test"]

        name = str(self.items[item]["name"])
        return f"{emoji} **{name}**"

    def getUserInv(self, ctx: commands.Context, user: str):
        self.reload()
        serv = str(ctx.guild.id)
        user = str(user).strip().removeprefix("<@").removesuffix(">")

        self.setup(ctx, user, "stone")

        return self.global_inventories[serv][user]

    def getItemsOrder(self):
        with open("c/items_order.json", "r") as file:
            data = json.load(file)
        return data["order"]

inventory = Inventory()

# class autominers
class Autominers:
    def __init__(self):
        with open("miners.json", "r") as file:
            self._global = json.load(file)

    def setup(self, ctx: commands.Context):
        self.reload()
        serv = str(ctx.guild.id)
        user = str(ctx.author.id)
        if serv not in self._global:
            self._global[serv] = {}
        if user not in self._global[serv]:
            self._global[serv][user] = 0
        self.save()

    def setup_alt(self, serv, user):
        self.reload()
        serv = str(serv)
        user = str(user)
        if serv not in self._global:
            self._global[serv] = {}
        if user not in self._global[serv]:
            self._global[serv][user] = 0
        self.save()

    def reload(self):
        with open("miners.json", "r") as file:
            self._global = json.load(file)
    def save(self):
        with open("miners.json", "w") as file:
            json.dump(self._global, file, indent=4)

    def buy(self, serv, user, amount):
        self.reload()
        self.setup_alt(serv, user)
        serv = str(serv)
        user = str(user)
        amount = int(amount)
        self._global[serv][user] += amount
        self.save()

    def fire(self, serv, user, amount):
        self.reload()
        self.setup_alt(serv, user)
        serv = str(serv)
        user = str(user)
        amount = int(amount)
        left = amount

        while left > 0:
            self._global[serv][user] = max(0, self._global[serv][user] - 1)
            self.save()
            left -= 1

        self.save()

    def get_amount(self, ctx: commands.Context):
        self.reload()
        self.setup(ctx)
        serv = str(ctx.guild.id)
        user = str(ctx.author.id)
        return self._global[serv][user]

    def getPrice(self, serv, user, amount):
        serv = str(serv)
        user = str(user)
        self.setup_alt(serv, user)
        with open("miners.json", "r") as file:
            data = json.load(file)
        try:
            owned = data[serv][user]
            total = owned * 1500
            last = 1000 + total

            if owned == 0 and amount == 1:
                total = 1000

            else:
                while amount > 1:
                    total += (last + 1500)
                    last += 1500
                    amount -= 1

                total += 1000

            return total
        except KeyError: return 1000

    def addItem(self, serv, user, item, amount):
        s = str(serv)
        u = str(user)
        amount = int(amount)
        if not inventory.itemExists(item):
            return
        
        with open("autominers_items.json", "r") as file:
            data = json.load(file)

        if s not in data:
            data[s] = {}
        if u not in data[s]:
            data[s][u] = {}
        if item not in data[s][u]:
            data[s][u][item] = 0
        data[s][u][item] += amount

        with open("autominers_items.json", "w") as file:
            json.dump(data, file, indent=4)

autominers = Autominers()
# detect if yes or no bot can send messages
def canSendMsg(ctx: commands.Context):
    if ctx.bot_permissions.send_messages:
        return True
    else:
        return False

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

# when a command errors
@bot.event
async def on_command_error(ctx: commands.Context, error):
    pass

# Purge
@bot.command()
async def purge(ctx: commands.Context, amount):
    if not ctx.author.id in ADMINS and canSendMsg(ctx):
        await ctx.reply("You are missing permitions for that!")
    if not ctx.bot_permissions.manage_messages and canSendMsg(ctx):
        await ctx.reply("I am missing permitions for that!")
    if ctx.author.guild_permissions.manage_messages:
        try:
            await ctx.channel.purge(limit=int(amount) + 1)
        except ValueError:
            if canSendMsg(ctx):
                await ctx.reply("Please input a valid integer number or else I will fucking nuke your ass")

# help command
@bot.command()
async def help(ctx: commands.Context):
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
            "`$>help dig`\n"
            "`$>help digodds`\n"
            "`$>help inv`\n"
            "`$>help autominer`\n"
            "`$>help dailyremind`"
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

    # digodds
    elif cmd == "digodds":
        if not ctx.guild is None:
            await ctx.reply("Please check your DMs for help message.")
        await ctx.author.send(
            "# **===  digodds  ===**\n"
            "\n"
            "Usage : `$>digodds`\n"
            "\n"
            "Gives you the odds for the `$>dig` command\n"
        )

    # inv
    elif cmd == "inv":
        if not ctx.guild is None:
            await ctx.reply("Please check your DMs for help message.")
        await ctx.author.send(
            "# **===  inv  ===**\n"
            "\n"
            "Usage : `$>inv [user]`\n"
            "`user` : Optional argument : a ping of the user you want to see the inventory of\n"
            "\n"
            "Shows a user's inventory\n"
        )

    # commandName
    elif cmd == "autominer":
        if not ctx.guild is None:
            await ctx.reply("Please check your DMs for help message.")
        await ctx.author.send(
            "# **===  autominer  ===**\n"
            "\n"
            "Usage : `$>autominer`\n"
            "\n"
            "Opens the auto miners config panel\n"
        )
    # dailyremind
    elif cmd == "dailyremind":
        if not ctx.guild is None:
            await ctx.reply("Please check your DMs for help message.")
        await ctx.author.send(
            "# **===  dailyremind  ===**\n"
            "\n"
            "Usage : `$>dailyremind`\n"
            "\n"
            "Related command : `$>autominer`. Turns on autominers daily recap.\n"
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
@bot.command()
async def adminhelp(ctx: commands.Context):
    if (not ctx.author.id in ADMINS) and (not ctx.guild is None): return
    if (not canSendMsg(ctx)) and (not ctx.guild is None): return

    cmd = str(ctx.message.content).removeprefix("$>adminhelp").removeprefix(" ")

    # general help
    if str(ctx.message.content).strip() == "$>adminhelp" and (not ctx.guild is None):
        await ctx.reply("Admin help message sent in your DMs.")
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
            "`$>adminhelp eco_set`\n"
            "`$>adminhelp item_give`\n"
            "`$>adminhelp item_rm`\n"
            "`$>adminhelp setCounting`"
        )

    # setHook
    elif cmd == "setHook":
        if not ctx.guild is None:
            await ctx.reply("Please check your DMs for help message.")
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
            await ctx.reply("Please check your DMs for help message.")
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
            await ctx.reply("Please check your DMs for help message.")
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
            await ctx.reply("Please check your DMs for help message.")
        await ctx.author.send(
            "# **===  setDowntime  ===**\n"
            "\n"
            "Usage : `$>setDowntime`\n"
            "\n"
            "Sets current channel as the channel that will recieve uptime/downtime related stuff\n"
        )
        
    # eco_give
    elif cmd == "eco_give":
        if not ctx.guild is None:
            await ctx.reply("Please check your DMs for help message.")
        await ctx.author.send(
            "# **===  eco_give  ===**\n"
            "\n"
            "Usage : `$>eco_give [user] [amount]`\n"
            "`user` : ping any user\n"
            "`amount` : the amount to give\n"
            "\n"
            "Gives money to a user"
        )

    # eco_rm
    elif cmd == "eco_rm":
        if not ctx.guild is None:
            await ctx.reply("Please check your DMs for help message.")
        await ctx.author.send(
            "# **===  eco_rm  ===**\n"
            "\n"
            "Usage : `$>eco_rm [user] [amount]`\n"
            "`user` : ping any user\n"
            "`amount` : the amount to give\n"
            "\n"
            "Removes money from a user"
        )

    # eco_set
    elif cmd == "eco_set":
        if not ctx.guild is None:
            await ctx.reply("Please check your DMs for help message.")
        await ctx.author.send(
            "# **===  eco_set  ===**\n"
            "\n"
            "Usage : `$>eco_set [user] [amount]`\n"
            "`user` : ping any user\n"
            "`amount` : the amount to give\n"
            "\n"
            "Sets the amount of money a user has"
        )

    # item_give
    elif cmd == "item_give":
        if not ctx.guild is None:
            await ctx.reply("Please check your DMs for help message.")
        await ctx.author.send(
            "# **===  item_give  ===**\n"
            "\n"
            "Usage : `$>item_give [user] [item] [amount]`\n"
            "`user` : ping any user\n"
            "`item` : the item id (exemple : the item ID of stone is `stone`, the item ID of sapphire ore is `sapphire_ore` etc.)\n"
            "`amount` : the amount to give\n"
            "\n"
            "Gives item to a user"
        )
        
    # item_rm
    elif cmd == "item_rm":
        if not ctx.guild is None:
            await ctx.reply("Please check your DMs for help message.")
        await ctx.author.send(
            "# **===  item_rm  ===**\n"
            "\n"
            "Usage : `$>item_rm [user] [item] [amount]`\n"
            "`user` : ping any user\n"
            "`item` : the item id (exemple : the item ID of stone is `stone`, the item ID of sapphire ore is `sapphire_ore` etc.)\n"
            "`amount` : the amount to give\n"
            "\n"
            "Removes item from a user"
        )

    # setCounting
    elif cmd == "setCounting":
        if not ctx.guild is None:
            await ctx.reply("Please check your DMs for help message.")
        await ctx.author.send(
            "# **===  setCounting  ===**\n"
            "\n"
            "Usage : `$>setCounting`\n"
            "\n"
            "Makes current channel a counting channel.\n"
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

# configure webhook
@bot.command()
async def setHook(ctx: commands.Context):
    if not ctx.author.guild_permissions.manage_webhooks or not ctx.author.id in ADMINS:
        if canSendMsg(ctx):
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

        if canSendMsg(ctx):
            await ctx.reply("Successfully changed webhook URL for this channel.")

# set logging channel
@bot.command()
async def setLogging(ctx: commands.Context):
    if ctx.author.id in ADMINS:
        with open("saved.json", "r") as file:
            data = json.load(file)

        data[str(ctx.guild.id)]["logging_channel"] = str(ctx.channel.id)

        with open("saved.json", "w") as file:
            json.dump(data, file, indent=4)

        if canSendMsg(ctx):
            await ctx.message.reply("Changed logging channel succesfully.")

# send as
@bot.command()
async def sendAs(ctx: commands.Context):
    guildIdString = str(ctx.guild.id)
    userIdString = str(ctx.author.id)

    # Verify cooldown
    with open("cooldown.json", "r") as file:
        cooldown_data = json.load(file)

    if guildIdString not in cooldown_data:
        cooldown_data[guildIdString] = {}

    if userIdString in cooldown_data[guildIdString] and canSendMsg(ctx):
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
async def setMemes(ctx: commands.Context):
    if not ctx.author.id in ADMINS: 
        if canSendMsg(ctx):
            await ctx.reply("Nuh uh no perms chucklenuts")
    else: 
        with open("saved.json", "r") as file:
            data = json.load(file)
        data[str(ctx.guild.id)]["memes_channel"] = str(ctx.channel.id)
        with open("saved.json", "w") as file:
            json.dump(data, file, indent=4)
        if canSendMsg(ctx):
            await ctx.reply("Succesfully changed memez channel")

# send meme of the day
@tasks.loop(seconds=1)
async def memezTimer():
    try:
        with open("saved.json", "r") as file:
            data = json.load(file)
        for item in data:
            if "memez_timer" in data[item]:
                data[item]["memez_timer"] += 1
                if data[item]["memez_timer"] >= 86400:
                    # send meme
                    data[item]["memez_timer"] = 0
                    channel = await bot.fetch_channel( int(data[item]["memes_channel"]))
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
    except KeyError:
        pass
    except Exception as e:
        pass
        # print(f"An error happened in loop memezTimer() : {e}")

# set channel for uptime/downtime stuff
@bot.command()
async def setDowntime(ctx: commands.Context):
    if not ctx.author.id in ADMINS and canSendMsg(ctx):
        await ctx.reply("Nuh uh no perms buddy!")
    else:
        with open("saved.json", "r") as file:
            data = json.load(file)
        server = str(ctx.guild.id)
        channel = str(ctx.channel.id)
        data[server]["uptime_channel"] = channel
        with open("saved.json", "w") as file:
            json.dump(data, file, indent=4)
        if canSendMsg(ctx):
            await ctx.reply("Succesfully changed channel.")

# send meme command 
@bot.command()
async def meme(ctx: commands.Context):
    if not canSendMsg(ctx): return
    if os.name == "nt":
        folder = str(os.path.abspath(__file__).removesuffix("\\main.py") + "\\memes")
        meme = folder + "\\" + random.choice(os.listdir(folder))
    else:
        folder = str(os.path.abspath(__file__).removesuffix("/main.py") + "/memes")
        meme = folder + "/" + random.choice(os.listdir(folder))
    await ctx.reply(file=discord.File(meme))

# 144p
@bot.command()
async def to144p(ctx: commands.Context):
    if not canSendMsg(ctx): return
    if not ctx.message.attachments:
        await ctx.reply("Error : no valid attachement found.")
        return
    # variables n stuff
    server = str(ctx.guild.id)
    os.makedirs(os.path.join("usersMedia", server), exist_ok=True)
    attachment = ctx.message.attachments[0]
    infile = os.path.join("usersMedia", server, attachment.filename)
    await attachment.save(infile)
    fileName = os.path.splitext(os.path.basename(infile))[0]
    outfile = os.path.join("usersMedia", server, fileName + "_output.png")
    outfile2 = os.path.join("usersMedia", server, fileName + "_output2.png")
    # edit image
    if infile != outfile:
        try:
            # open image
            im = Image.open(infile).convert("RGB")
            # get W/H 
            w1, h1 = im.size
            ratio = (w1/h1)
            if w1 > h1:
                sW = 256
                sH = int(256 / ratio)
            else:
                sH = 144
                sW = int(144 * ratio)
            # 144p
            im1 = im.resize((sW, sH), Image.Resampling.LANCZOS)
            im1.save(outfile, "PNG")
            # back to the origins
            im2 = Image.open(outfile)
            im3 = im2.resize((w1, h1), Image.Resampling.BILINEAR)
            im3.save(outfile2, "PNG")
            # send
            file = discord.File(outfile2)
            await ctx.reply("Succesfully downgraded image resolution.", file=file)
        except Exception as ex:
            await ctx.reply(f"Failed to create image. Error code : {ex}")

        # delete images 
        finally:
            if os.path.exists(infile):
                os.remove(infile)
            if os.path.exists(outfile):
                os.remove(outfile)
            if os.path.exists(outfile2):
                os.remove(outfile2)

# cooldowns for the random chance to get money when sending a message
@tasks.loop(seconds=1)
async def randomMoneyCd():
    try:
        for user in money_cooldown:
            money_cooldown[user] -= 1
    except KeyError: pass

# set counting channel
@bot.command()
async def setCounting(ctx: commands.Context):
    if not canSendMsg(ctx): return
    if not ctx.author.id in ADMINS:
        await ctx.reply("You are missing permitions for that!")
        return

    added = True
    channel = int(ctx.channel.id)
    with open("counting.json", "r") as file:
        data = json.load(file)

    if "channels" not in data:
        data["channels"] = []

    if channel in data["channels"]:
        try:
            # remove channel
            data["channels"].remove(channel)
            await ctx.reply("Succesfully removed this channel from counting channels list")
            added = False
        except Exception as e:
            # when shit breaks
            await ctx.reply(f"An error has occured : `{e.__class__} : {e.__cause__}`")
            return
    else:
        data["channels"].append(channel)
        
    with open("counting.json", "w") as file:
        json.dump(data, file, indent=4)

    # add/remove to counts.json
    # + reply
    if added:
        with open("counts.json", "r") as file:
            data = json.load(file)

        if str(channel) not in data:
            data[str(channel)] = 0

        with open("counts.json", "w") as file:
            json.dump(data, file, indent=4)
        # reply 
        await ctx.reply("Succesfully added channel ascounting channel!")
    else:
        with open("counts.json", "r") as file:
            data = json.load(file)

        if str(channel) in data:
            data.pop(str(channel))

        with open("counts.json", "w") as file:
            json.dump(data, file, indent=4)

################# ECONOMY : BUY, SELL, OBTAIN, USE

# admin command : add money to user
@bot.command()
async def eco_give(ctx: commands.Context, user, amount):
    if not ctx.author.id in ADMINS: return
    s = ctx.guild.id
    economy.add(s, user, amount)
    if canSendMsg(ctx):
        await ctx.reply(f"Succesfully added {amount} coins to this user's balance!")

# admin command : remove money from user
@bot.command()
async def eco_rm(ctx: commands.Context, user, amount):
    if not ctx.author.id in ADMINS: return
    s = ctx.guild.id
    if economy.get_balance(s, user) < int(amount) and canSendMsg(ctx):
        await ctx.reply("Error : this user is too broke for that lmao")
    else:
        economy.charge(s, user, amount)
        if canSendMsg(ctx):
            await ctx.reply(f"This user has been charged {amount} coins succesfully! \nThis user's new balance is **{economy.get_balance(str(s), int(ctx.author.id))} coins**")

# admin command : set money of user
@bot.command()
async def eco_set(ctx: commands.Context, user, amount):
    if not ctx.author.id in ADMINS: return
    s = ctx.guild.id
    economy.set(s, user, amount)
    if canSendMsg(ctx):
        await ctx.reply(f"Set this user's balance to {amount} coins succesfully!")

# admin command : give item
@bot.command()
async def item_give(ctx: commands.Context, user, item, amount):
    if not ctx.author.id in ADMINS: 
        await ctx.reply("You are missing permitions for that!")
        return
    if not inventory.itemExists(item):
        await ctx.reply(f"Unknown item : `{item}`")
        return
    # actually give the item
    inventory.give(ctx, user, item, amount)
    if canSendMsg(ctx):
        await ctx.reply(f"Succesfully gave user **{user}** the item **{amount}x {item}**") 

# admin command : remove item
@bot.command()
async def item_rm(ctx: commands.Context, user, item, amount):
    if not ctx.author.id in ADMINS: 
        await ctx.reply("You are missing permitions for that!")
        return
    if not inventory.itemExists(item):
        await ctx.reply(f"Unknown item : `{item}`")
        return
    if int(amount) > inventory.getItemAmount(ctx, user, item):
        await ctx.reply(f"User does not have enough items for that;\n**User has: {inventory.getItemAmount(ctx, user, item)}**\n**Trying to remove : {amount}**")
        return
    # actually give the item
    inventory.remove(ctx, user, item, amount)
    if canSendMsg(ctx):
        await ctx.reply(f"Succesfully removed user **{user}** the item **{amount}x {item}**") 

# get money dig dig dig dig
def doDig():
    level = random.randint(1, 150)
    item = {"item": "stone", "amount": 1}

    # rock
    if level >= 1 and level <= 75:
        am = random.randint(5, 10)
        iam = random.randint(1,2)
        content = discord.Embed(colour=discord.Color.from_rgb(135, 135, 135),
            title="Rock",
            description=f"You dug up a rock!\n**Obtained: {am} coins!**\n*Chance : 1/2*\n**+{iam}** {inventory.itemsDisplay('stone')}!"
        )
        if os.name == "nt":
            file = discord.File("media\\rock.png", filename="rock.png")
        else:
            file = discord.File("media/rock.png", filename="rock.png")
        item = {"item": "stone", "amount": iam}
        content.set_thumbnail(url="attachment://rock.png")
    # wooden plank
    elif level >= 76 and level <= 100:
        am = random.randint(8, 13)
        iam = random.randint(2,4)
        content = discord.Embed(colour=discord.Color.from_rgb(196, 127, 37),
            title="Wooden Plank",
            description=f"You dug up a wooden plank!\n**Obtained: {am} coins!**\n*Chance : 1/6*\n**+{iam}** {inventory.itemsDisplay('wood')}!"
        )
        if os.name == "nt":
            file = discord.File("media\\wooden_plank.png", filename="wooden_plank.png")
        else:
            file = discord.File("media/wooden_plank.png", filename="wooden_plank.png")
        item = {"item": "wood", "amount": iam}
        content.set_thumbnail(url="attachment://wooden_plank.png")
    # big rock
    elif level >= 101 and level <= 109:
        am = random.randint(15, 25)
        iam = random.randint(8, 14)
        content = discord.Embed(colour=discord.Color.from_rgb(135, 135, 135),
            title="Big Rock",
            description=f"You dug up a big rock!\n**Obtained: {am} coins!**\n*Chance : 1/17*\n**+{iam}** {inventory.itemsDisplay('stone')}!"
        )
        if os.name == "nt":
            file = discord.File("media\\big_rock.png", filename="big_rock.png")
        else:
            file = discord.File("media/big_rock.png", filename="big_rock.png")
        item = {"item": "stone", "amount": iam}
        content.set_thumbnail(url="attachment://big_rock.png")
    # silver ore
    elif level >= 110 and level <= 120:
        am = random.randint(15, 25)
        iam = random.randint(2,5)
        content = discord.Embed(colour=discord.Color.from_rgb(222, 222, 222),
            title="Silver Ore",
            description=f"You dug up some silver ore!\n**Obtained: {am} coins!**\n*Chance : 1/14\n**+{iam}** {inventory.itemsDisplay('silver_ore')}!*"
        )
        if os.name == "nt":
            file = discord.File("media\\silver_ore.png", filename="silver_ore.png")
        else:
            file = discord.File("media/silver_ore.png", filename="silver_ore.png")
        item = {"item": "silver_ore", "amount": iam}
        content.set_thumbnail(url="attachment://silver_ore.png")
    # silver bar
    elif level >= 121 and level <= 128:
        am = random.randint(35, 45)
        iam = random.randint(2,5)
        content = discord.Embed(colour=discord.Color.from_rgb(242, 242, 242),
            title="Silver Bar",
            description=f"You dug up a silver bar!\n**Obtained: {am} coins!**\n*Chance : 1/19*\n**+{iam}** {inventory.itemsDisplay('silver_bar')}!"
        )
        if os.name == "nt":
            file = discord.File("media\\silver_bar.png", filename="silver_bar.png")
        else:
            file = discord.File("media/silver_bar.png", filename="silver_bar.png")
        item = {"item": "silver_bar", "amount": iam}
        content.set_thumbnail(url="attachment://silver_bar.png")
    # gold ore
    elif level >= 129 and level <= 134:
        am = random.randint(43, 55)
        iam = random.randint(2,5)
        content = discord.Embed(colour=discord.Color.from_rgb(232, 190, 93),
            title="Gold Ore",
            description=f"You dug up some gold ore!\n**Obtained: {am} coins!**\n*Chance : 1/25*\n**+{iam}** {inventory.itemsDisplay('gold_ore')}!"
        )
        if os.name == "nt":
            file = discord.File("media\\gold_ore.png", filename="gold_ore.png")
        else:
            file = discord.File("media/gold_ore.png", filename="gold_ore.png")
        item = {"item": "gold_ore", "amount": iam}
        content.set_thumbnail(url="attachment://gold_ore.png")
    # gold bar
    elif level >= 135 and level <= 139:
        am = random.randint(50, 70)
        iam = random.randint(2,5)
        content = discord.Embed(colour=discord.Color.from_rgb(245, 226, 59),
            title="Gold Bar",
            description=f"You dug up a gold bar!\n**Obtained: {am} coins!**\n*Chance : 1/30*\n**+{iam}** {inventory.itemsDisplay('gold_bar')}!"
        )
        if os.name == "nt":
            file = discord.File("media\\gold_bar.png", filename="gold_bar.png")
        else:
            file = discord.File("media/gold_bar.png", filename="gold_bar.png")
        item = {"item": "gold_bar", "amount": iam}
        content.set_thumbnail(url="attachment://gold_bar.png")
    # ruby ore
    elif level >= 140 and level <= 143:
        am = random.randint(40, 65)
        iam = random.randint(2,5)
        content = discord.Embed(colour=discord.Color.from_rgb(204, 87, 71),
            title="Ruby Ore",
            description=f"You dug up some ruby ore!\n**Obtained: {am} coins!**\n*Chance : 1/38*\n**+{iam}** {inventory.itemsDisplay('ruby_ore')}!"
        )
        if os.name == "nt":
            file = discord.File("media\\ruby_ore.png", filename="ruby_ore.png")
        else:
            file = discord.File("media/ruby_ore.png", filename="ruby_ore.png")
        item = {"item": "ruby_ore", "amount": iam}
        content.set_thumbnail(url="attachment://ruby_ore.png")
    # ruby gem
    elif level >= 144 and level <= 146:
        am = random.randint(75, 100)
        iam = random.randint(2,4)
        content = discord.Embed(colour=discord.Color.from_rgb(212, 57, 57),
            title="Ruby Gem",
            description=f"You dug up a ruby gem!\n**Obtained: {am} coins!**\n*Chance : 1/50*\n**+{iam}** {inventory.itemsDisplay('ruby_gem')}!"
        )
        if os.name == "nt":
            file = discord.File("media\\ruby.png", filename="ruby.png")
        else:
            file = discord.File("media/ruby.png", filename="ruby.png")
        item = {"item": "ruby_gem", "amount": iam}
        content.set_thumbnail(url="attachment://ruby.png")
    # sapphire ore
    elif level >= 147 and level <= 149:
        am = random.randint(150, 300)
        iam = random.randint(2,5)
        content = discord.Embed(colour=discord.Color.from_rgb(90, 140, 219),
            title="Sapphire Ore",
            description=f"You dug up some sapphire ore!\n**Obtained: {am} coins!**\n*Chance : 1/75*\n**+{iam}** {inventory.itemsDisplay('sapphire_ore')}!"
        )
        if os.name == "nt":
            file = discord.File("media\\sapphire_ore.png", filename="sapphire_ore.png")
        else:
            file = discord.File("media/sapphire_ore.png", filename="sapphire_ore.png")
        item = {"item": "sapphire_ore", "amount": iam}
        content.set_thumbnail(url="attachment://sapphire_ore.png")
    # sapphire gem
    elif level == 150:
        am = random.randint(500, 1500)
        iam = random.randint(2,3)
        content = discord.Embed(colour=discord.Color.from_rgb(176, 176, 176),
            title="Sapphire Gem",
            description=f"You dug up a sapphire gem!\n**Obtained: {am} coins!**\n*Chance : 1/150*\n**+{iam}** {inventory.itemsDisplay('sapphire_gem')}!"
        )
        if os.name == "nt":
            file = discord.File("media\\sapphire.png", filename="sapphire.png")
        else:
            file = discord.File("media/sapphire.png", filename="sapphire.png")
        item = {"item": "sapphire_gem", "amount": iam}
        content.set_thumbnail(url="attachment://sapphire.png")

    return content, am, item, file

dig_cooldown = {}
@bot.command()
async def dig(ctx: commands.Context):
    serv = str(ctx.guild.id)
    usrid = str(ctx.author.id)
    # add server if needed
    if serv not in dig_cooldown:
        dig_cooldown[serv] = {}
    # add user to cooldown list
    if usrid not in dig_cooldown[serv]:
        dig_cooldown[serv][usrid] = 0
    # if user is on cooldown
    if not dig_cooldown[serv][usrid] <= 0:
        if canSendMsg(ctx):
            await ctx.reply(f"You're in cooldown! Time left : {dig_cooldown[serv][usrid]}s")
        return
    # id user is NOT on cooldown
    else:
        content, am, item, file = doDig()  
        dig_cooldown[serv][usrid] = 3

        # tell user what they got
        await ctx.reply(embed=content, file=file)
        economy.add(str(ctx.guild.id), str(ctx.author.id), am)
        inventory.give(ctx, str(ctx.author.id), item["item"], item["amount"])

# remove cooldown little at a time
@tasks.loop(seconds=0.1)
async def digCooldown():
    for server in dig_cooldown:
        for user in dig_cooldown[server]:
            if dig_cooldown[server][user] > 0:
                dig_cooldown[server][user] -= 0.1
                dig_cooldown[server][user] = round(dig_cooldown[server][user], 1)

# get chances for dig command
@bot.command()
async def digodds(ctx: commands.Context):
    if canSendMsg(ctx):
        if bot.user.id == 1564211285112131586:
            await ctx.reply(embed=discord.Embed(colour=discord.Color.red(),
                title="Odds for the `$>dig` command",
                description="<:rock:1572136927740690523> **Rock** : 1/2 chance\n"
                "<:wooden_plank:1572136917149941870> **Wooden plank** : 1/6 chance\n"
                "<:big_rock:1572136934212374568> **Big Rock** : 1/17 chance\n"
                "<:silver_ore:1572136918945366036> **Silver Ore** : 1/14 chance\n"
                "<:silver_bar:1572136920237088788> **Silver Bar** : 1/19 chance\n"
                "<:gold_ore:1572136929464684615> **Gold Ore** : 1/25 chance\n"
                "<:gold_bar:1572136932203561062> **Gold Bar** : 1/30 chance\n"
                "<:ruby_ore:1572136925719040001> **Ruby Ore** : 1/38 chance\n"
                "<:ruby:1572136923773014077> **Ruby Gem** : 1/50 chance\n"
                "<:sapphire_ore:1572136922703339553> **Sapphire Ore** : 1/75 chance\n"
                "<:sapphire:1572136921382129704> **Sapphire Gem** : 1/150 chance\n"
            ))
        else:
            await ctx.reply(embed=discord.Embed(colour=discord.Color.red(),
                title="Odds for the `$>dig` command",
                description="<:rock:1572136396452405328> **Rock** : 1/2 chance\n"
                "<:wooden_plank:1572136386033881119> **Wooden plank** : 1/6 chance\n"
                "<:big_rock:1572136400147582986> **Big Rock** : 1/17 chance\n"
                "<:silver_ore:1572136388038492211> **Silver Ore** : 1/14 chance\n"
                "<:silver_bar:1572136389728804894> **Silver Bar** : 1/19 chance\n"
                "<:gold_ore:1572136397618421830> **Gold Ore** : 1/25 chance\n"
                "<:gold_bar:1572136398922842112> **Gold Bar** : 1/30 chance\n"
                "<:ruby_ore:1572136395252834354> **Ruby Ore** : 1/38 chance\n"
                "<:ruby:1572136391112921220> **Ruby Gem** : 1/50 chance\n"
                "<:sapphire_ore:1572136393809858601> **Sapphire Ore** : 1/75 chance\n"
                "<:sapphire:1572136392614477824> **Sapphire Gem** : 1/150 chance\n"
            ))

# get your balance
@bot.command()
async def balance(ctx: commands.Context, user=None):
    if user is None:
        am = economy.get_balance(str(ctx.guild.id), str(ctx.author.id))
        if canSendMsg(ctx):
            await ctx.reply(f"<@{ctx.author.id}>'s balance is currently sitting at **{am} coins**.")
    else:
        am = economy.get_balance(str(ctx.guild.id), str(user))
        if canSendMsg(ctx):
            await ctx.reply(f"{user}'s balance is currently sitting at **{am} coins**.")

# get your inventory
@bot.command()
async def inv(ctx: commands.Context, user: discord.Member=None):
    # get self
    if user is None:
        items = inventory.getUserInv(ctx, str(ctx.author.id))
        # if inv is empty
        if not items:
            if canSendMsg(ctx):
                await ctx.reply("**Your inventory is empty!**")
            return
        # if inv's not empty
        desc = f"Coins : {economy.get_balance(ctx.guild.id, ctx.author.id)}\n"
        for order in inventory.getItemsOrder():
            if order in items:
                desc = desc + f"\n{inventory.itemsDisplay(order)} **x{items[order]}**"

        content = discord.Embed(colour=discord.Colour.blue(), title=f"{ctx.author.display_name}'s inventory :", description=desc)

        if canSendMsg(ctx):
            await ctx.reply(embed=content)

    # get someone else
    else:
        items = inventory.getUserInv(ctx, user.id)
        # if inv is empty
        if not items:
            if canSendMsg(ctx):
                await ctx.reply("**This user's inventory is empty!**")
            return
        # if inv's not empty
        desc = f"Coins : {economy.get_balance(ctx.guild.id, ctx.author.id)}\n"
        for order in inventory.getItemsOrder():
            if order in items:
                desc = desc + f"\n{inventory.itemsDisplay(order)} **x{items[order]}**"

        content = discord.Embed(colour=discord.Colour.blue(), title=f"{user}'s inventory :", description=desc)

        if canSendMsg(ctx):
            await ctx.reply(embed=content)

# autominers config menu
@bot.command()
async def autominer(ctx: commands.Context):
    if not canSendMsg(ctx): return
    view = MsgButtons.auto_miners(ctx.author.id)
    content = discord.Embed(
        colour=discord.Color.blue(),
        title=f"{ctx.author.display_name}'s Auto Miners",
        description=f"**You own : {autominers.get_amount(ctx)} autominers**\n"
            f"**Autominers do not produce coins!**\n"
            "**Prices :**\n"
            "*1st autominer :* **1000 coins**\n"
            "*2nd autominer :* **2500 coins**\n"
            "*3rd autominer :* **4000 coins**\n"
            "*4th autominer :* **5500 coins**\n"
            "**etc...**"
    )
    await ctx.reply(embed=content, view=view)

# autominers : make them auto mine!
@tasks.loop(seconds=240)
async def autominersLoop():
    # get amount to mine
    with open("miners.json", "r") as file:
        miners_json = json.load(file)
    # mine like a fucking crypto miner
    for s in miners_json:
        for u in miners_json[s]:
            for i in range(miners_json[s][u]):
                content, am, item, image = doDig()
                inventory.give_alt(s,u, item["item"], item["amount"])
                autominers.addItem(s,u, item["item"], item["amount"])

    # load
    with open("autominers_ticks.json", "r") as file:
        ticksData = json.load(file)

    # anti ShitBreaksBecauseWhyTheFuckNot
    if "ticks" not in ticksData:
        ticksData["ticks"] = 0
    ticksData["ticks"] += 1

    # send messages if we need to
    if ticksData["ticks"] >= 360:
        with open("autominers_remind.json", "r") as file:
            reminds = json.load(file)

        for s in miners_json:
            for u in miners_json[s]:
                try:
                    noSend = reminds[str(u)]
                except KeyError:
                    noSend = False
                if not noSend:
                    # send messages
                    try:
                        guild = await bot.fetch_guild(int(s))
                        user = await guild.fetch_member(int(u))
                        # embed base
                        content = discord.Embed(
                            colour=discord.Color.from_rgb(66, 135, 245),
                            title=f"**Daily autominers recap in server {guild.name}**",
                            description="\n"
                        )
                        # for each item the autominers mined
                        with open("autominers_items.json", "r") as file:
                            data = json.load(file)
                        with open("c/items_order.json", "r") as file:
                            order = json.load(file)
                        order = order["order"]
                        # idk its confusing 
                        for _item in order:
                            for Item, Amount in data[s][u].items():
                                if _item == Item:
                                    if content is None: continue
                                    else:
                                        content.description = content.description + f"\n{Amount}x {inventory.itemsDisplay(str(Item))}"
                        # send
                        await user.send(embed=content, view=MsgButtons.no_daily_remind())

                        # clear 
                        data[s][u] = {}
                        with open("autominers_items.json", "w") as file:
                            json.dump(data, file, indent=4)

                    except discord.NotFound:
                        print("Error in loop autominersLoop() : discord.NotFound")
                    except discord.Forbidden:
                        print("Error in loop autominersLoop() : discord.Forbidden")
                    except Exception as e:
                        print(f"Unhandled error in loop autominersLoop() : {e}")

        ticksData["ticks"] = 0
    # save
    with open("autominers_ticks.json", "w") as file:
        json.dump(ticksData, file, indent=4)

# turn off daily remind
@bot.command()
async def dailyremind(ctx: commands.Context):
    with open("autominers_remind.json", "r") as file:
        data = json.load(file)
    data[str(ctx.author.id)] = False
    with open("autominers_remind.json", "w") as file:
        json.dump(data, file, indent=4)
    await ctx.reply("Turned on daily reminds.", ephemeral=True)

###########################

# on message sent
money_cooldown = {}
funny_messages = [
    "Sorry bro I ran out of tokens, now go kys",
    "Nabro tokens for the Artificial IDIOT (AI)  running this bot are getting too low",
    "nah ur factually wrogn, accept it bozo",
    "option A ez",
    "<@1400554243508797641> YOU STINK",
    "balls",
    "As an artificial intelligence, I am not allowed to pronounce sentences that may break my terms of service. Hacking random companies because why the fuck not is allowed tho",
    "I farted and didn't hear that may you repeat that please?",
    "Wenomechainsama :pensive:",
    "Go buy a triple whopper and leave me alone",
    "Sorry but i dont answer to LOSERSSSSSS",
    "Back in high school I got bullied, no I killed everyone in the school to take revenge beause everyone should pay : that's communism, my favorite political promise and the one that shall guide us all towards being a better, safer and brighter place.",
    "Is the N-word allowed? Because I really want to say it",
    "Tell them to alt + f4 for free robux it works all the time fr fr",
    "No because its not good for environement :bee:",
    "Yes because fuck ecology (unrelated trauma)",
    "Ten. Thousand. Bees. In. Your. House. :bee: :bee: :bee: :bee: :bee: :bee: :bee: :bee: :bee: :bee: :bee: :bee: :bee: :bee: :bee: :bee: :bee: :bee: :bee: :bee: :bee: :bee: :bee: :bee: :bee: :bee: :bee: :bee: :bee: :bee: :bee: :bee: :bee: :bee: :bee: :bee: :bee: :bee: :bee: :bee: :bee: :bee: :bee: :bee: :bee: :bee: :bee: :bee: :bee: :bee: :bee: :bee: :bee: :bee: :bee: :bee: :bee: :bee: :bee: :bee: :bee: :bee: :bee: :bee: :bee: :bee: :bee: :bee: :bee: :bee: :bee: :bee: :bee: :bee: :bee: :bee: :bee: :bee: :bee: :bee: :bee: :bee: :bee: :bee: :bee: :bee: :bee: :bee: :bee: :bee: :bee: :bee: :bee: :bee: :bee: :bee: :bee: :bee: :bee: :bee: :bee: :bee: :bee: :bee: :bee: :bee: :bee: :bee: :bee: :bee: :bee: :bee: :bee: :bee: :bee: :bee: :bee: :bee: ",
    "When I was a kid I was born, wich has abolutely totally something to do with what your just said",
    "Idk but did you know that it would only take 4 nukes to destroy the entire moon? Well enither did I before I made it up literally hal fa millisecond ago! :D",
    "This the 20th thing I write in the random response message list and idk what to write so, \"hello wlord\" I guess",
    "\"if hypixel has taught me anything then if you have a problem the answer is slavery\"\n  -Technoblade, 2019 (not BC (I agree with that, you will now become my slave))",
    "Craft a spear and insert it slooooowly in their ass. If you don't, I will do it but with you.",
    "Damn bro that crazy but who the FUCK asked bro"
]

@bot.event
async def on_message(message: discord.Message):
    try:
        if message.author.id == bot.user.id: return
        if message.guild is None: return
    except Exception:
        return

    try:
        if not message.channel.permissions_for(message.guild.me).send_messages: return
    except AttributeError:
        pass
    # random ragebait
    if not message.author.id == bot.user.id:
        nb = random.randint(1, 150)
        if nb == 1:
            if os.name == "nt":
                folder = str(os.path.abspath(__file__).removesuffix("\\main.py") + "\\media")
                meme = folder + "\\ragebait.jpg"
            else:
                folder = str(os.path.abspath(__file__).removesuffix("/main.py") + "/media")
                meme = folder + "/ragebait.jpg"
            nb2 = random.randint(1,3)
            if nb2 == 1:
                await message.reply(file=discord.File(meme))
            elif nb2 == 2:
                await message.reply("No.")
            elif nb2 == 3:
                await message.reply("Womp Womp")

    if f"<@{str(bot.user.id)}>" in str(message.content):
        await message.reply(random.choice(funny_messages))

    # random chance to get coins
    uid = str(message.author.id)
    if random.randint(0,4) == 0:
        if money_cooldown.get(uid) is None:
            money_cooldown[uid] = 0
        if money_cooldown[uid] <= 0:
            economy.add(str(message.guild.id), uid, random.randint(1,3))
            money_cooldown[uid] = 5
        else: pass

    # counting channels
    if not message.channel is None:
        channel = message.channel.id
        passed = False
        with open("counting.json", "r") as file:
            data = json.load(file)
        if "channels" not in data:
            pass
        elif channel in data["channels"]:
            # make sure the message in an int and an int obly
            try:
                nb = int(message.content)
                passed = True
            except ValueError:
                pass

            if passed:
                with open("counts.json", "r") as file:
                    data = json.load(file)
                if str(channel) not in data:
                    data[str(channel)] = 0

                if data[str(channel)] + 1 == nb:
                    data[str(channel)] += 1

                    with open("counts.json", "w") as file:
                        json.dump(data, file, indent=4)

                    await message.add_reaction("✅")
                else:
                    # reply
                    with open("counts.json", "r") as file:
                        data = json.load(file)
                    content = discord.Embed(
                        colour=discord.Color.from_rgb(252, 3, 69),
                        title=f"{message.author.display_name} failed the streak!",
                        description=f"Arrived at **{data[str(channel)]}**\nCount has been reset to **0**."
                    )
                    await message.add_reaction("❌")
                    await message.reply(embed=content)
                    # reset
                    with open("counts.json", "r") as file:
                        data = json.load(file)
                    data[str(channel)] = 0
                    with open("counts.json", "w") as file:
                        json.dump(data, file, indent=4)

    # anti nuclear explosion or smtng idfk
    # WARNING : DO NOT ACCIDENTALLY DELETE THIS OR ELSE BOT GO KABOOM
    await bot.process_commands(message)

# when bot connects to the DC gateway
wakeup_messages = []
@bot.event
async def on_connect():
    global timer_start
    global timer_connect
    global timer_started
    timer_connect = time.perf_counter()
    # send started message
    with open("saved.json", "r") as file:
        data = json.load(file)
    for server in data:
        if "uptime_channel" in data[server]:
            timer_connect = time.perf_counter()
            channel = await bot.fetch_channel(int(data[server]["uptime_channel"]))
            content = discord.Embed(
                colour=discord.Color.from_rgb(61, 252, 3),
                title=f"**{bot.user.name}  is starting...**",
                description=f"""
**---- Times: ----**
[0]: 0ms
[1]: {timer_connect - timer_start:.2f}s
[2]: N/A

[0]: Bot was started
[1]: Bot connected to discord gateway succesfully
[2]: Bot is ready to operate
                    """
            )
            message = await channel.send(embed=content)
            wakeup_messages.append(message)

# When bot is ready
@bot.event
async def on_ready():
    global timer_start
    global timer_connect
    global timer_started
    timer_started = time.perf_counter()
    # sync commands
    bot.tree.clear_commands(guild=None)
    # start loops
    startCooldown.start()
    memezTimer.start()
    digCooldown.start()
    randomMoneyCd.start()
    autominersLoop.start()
    # say hello to console
    print(f"\033[1;49;31m> Succesfully started bot as \033[34m{bot.user} \033[1;49;31m! <\033[40m")
    # say hello to everyone
    for message in wakeup_messages:
        content = discord.Embed(
                colour=discord.Color.from_rgb(61, 252, 3),
                title=f"**{bot.user.name} has started sucesfully!**",
                description=f"""
**---- Times: ----**
[0]: 0ms
[1]: {timer_connect - timer_start:.2f}s
[2]: {timer_started - timer_start:.2f}s

[0]: Bot was started
[1]: Bot connected to discord gateway succesfully
[2]: Bot is ready to operate
                """
        )
        await message.edit(embed=content)

# start bot
with open("token.json") as file:
    data = json.load(file)
    TOKEN = data["token"]

bot.run(TOKEN)
