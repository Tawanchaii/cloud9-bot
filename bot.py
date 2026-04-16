import discord
import os

TOKEN = os.getenv("MTQ5NDQzMzk3ODAyNTc3NTE3Nw.GfwIyB.woGmjQ8T3Fcsa8fuwb5xSaFmBooBo2O7a6SkHY")

intents = discord.Intents.default()
client = discord.Client(intents=intents)

@client.event
async def on_ready():
    print(f"Logged in as {client.user}")

    await client.change_presence(
        status=discord.Status.online,
        activity=discord.Streaming(
            name="C9 Era",
            url="https://twitch.tv/cloud9"
        )
    )

client.run(TOKEN)