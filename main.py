import os
import nextcord
from nextcord.ext import commands
import requests

TOKEN = os.getenv("DISCORD_TOKEN")
API_URL = os.getenv("API_URL")
API_KEY = os.getenv("API_KEY")

bot = commands.Bot(command_prefix="!")

def api(path, method="GET"):
    headers = {"X-API-Key": API_KEY}

    if method == "GET":
        return requests.get(API_URL + path, headers=headers).json()
    if method == "POST":
        return requests.post(API_URL + path, headers=headers).json()

@bot.command()
async def status(ctx):
    res = api("/server/status")
    await ctx.send(f"**TrueNAS Server:** {'🟢 Online' if res['up'] else '🔴 Offline'}")

@bot.command()
async def mc(ctx):
    res = api("/minecraft/status")
    if res['online']:
        await ctx.send(f"🟢 MC Online — Players: {res['players']} — Latency: {res['latency']}ms")
    else:
        await ctx.send("🔴 Minecraft Offline")

@bot.command()
async def svc(ctx, name, action):
    res = api(f"/service/{name}/{action}", "POST")
    await ctx.send(f"{name} → {action}\n```\n{res['result']}\n```")

bot.run(TOKEN)
