import discord
from discord.ext import commands

TOKEN = "TON_TOKEN_ICI"

intents = discord.Intents.all()
bot = commands.Bot(command_prefix="/", intents=intents)

# Définition des paliers XP et rangs
RANKS = [
    (0, 1000, "F"),
    (1000, 10000, "E"),
    (10000, 20000, "D"),
    (20000, 50000, "C"),
    (50000, 100000, "B"),
    (100000, 500000, "A"),
    (500000, 1000000, "S"),
    (1000000, 5000000, "National"),
    (5000000, 10000000, "Low Monarch"),
    (10000000, 50000000, "High Monarch"),
    (50000000, float('inf'), "Shadow Monarch")
]

# Stockage XP utilisateurs
user_xp = {}

def get_rank(xp):
    for low, high, rank in RANKS:
        if low <= xp < high:
            return rank
    return "F"

def xp_bar(xp, current_rank):
    # Trouve le palier du rang actuel
    low, high = next((low, high) for low, high, r in RANKS if r == current_rank)
    bar_length = 20
    filled_length = int((xp - low) / (high - low) * bar_length)
    bar = "█" * filled_length + "░" * (bar_length - filled_length)
    return f"[{bar}] {{xp}} / {{high}}"

@bot.command()
async def xp(ctx):
    uid = ctx.author.id
    xp = user_xp.get(uid, 0)
    rank = get_rank(xp)
    bar = xp_bar(xp, rank)
    await ctx.send(f"Rang : {{rank}}\nXP : {{bar}}")

@bot.command()
async def addxp(ctx, amount: int):
    uid = ctx.author.id
    user_xp[uid] = user_xp.get(uid, 0) + amount
    rank = get_rank(user_xp[uid])
    bar = xp_bar(user_xp[uid], rank)
    await ctx.send(f"Tu as gagné {{amount}} XP !\nRang : {{rank}}\nXP : {{bar}}")

bot.run(TOKEN)