import discord
from discord.ext import commands
import requests
import os
from dotenv import load_dotenv
import json

# Load environment variables
load_dotenv()

# File to track member count
MEMBER_COUNT_FILE = "member_count.json"

def load_member_count():
    """Load the current member count from file"""
    if os.path.exists(MEMBER_COUNT_FILE):
        with open(MEMBER_COUNT_FILE, 'r') as f:
            data = json.load(f)
            return data.get('count', 0)
    return 0

def save_member_count(count):
    """Save the current member count to file"""
    with open(MEMBER_COUNT_FILE, 'w') as f:
        json.dump({'count': count}, f)

# Bot setup
intents = discord.Intents.default()
intents.members = True
intents.message_content = True

bot = commands.Bot(command_prefix='!', intents=intents)

# Webhook URL
WEBHOOK_URL = "https://discord.com/api/webhooks/1469057664834338999/swTesDmnAUmOvkb8PqaSWX8EzRrNZZYN2B4OY3uFCCb4KSyCMHdt9zHMJ1NoKvnLBfLS"

@bot.event
async def on_ready():
    print(f'{bot.user} is now online!')
    print(f'Bot is in {len(bot.guilds)} server(s)')
    
    # Initialize member count if needed
    for guild in bot.guilds:
        current_count = guild.member_count
        saved_count = load_member_count()
        if saved_count == 0:
            save_member_count(current_count)
            print(f'Initialized member count: {current_count}')
        else:
            print(f'Current member count: {current_count}, Tracked joins: {saved_count}')

@bot.event
async def on_member_join(member):
    """Send welcome message when a new member joins"""
    
    # Load and increment member count
    member_count = load_member_count()
    member_count += 1
    save_member_count(member_count)
    
    # Create embed
    embed = {
        "description": f"**Welcome to RoDope!**\n\n• **get your roles in** <#1370813641926115328>\n\n• **remember to read the** <#1297700590004211712>\n\n• **check out our stock!**\n\nYou are our **{member_count}th member!**",
        "color": 0xFFFFFF,
        "thumbnail": {
            "url": "https://cdn.discordapp.com/attachments/1368124649598095410/1469064175060779089/rodope.png"
        }
    }
    
    # Send via webhook
    data = {
        "content": f"<@{member.id}>",
        "embeds": [embed],
        "username": "RoDope Welcomer"
    }
    
    try:
        response = requests.post(WEBHOOK_URL, json=data)
        if response.status_code == 204 or response.status_code == 200:
            print(f"✅ Welcome message sent for {member.name} (Member #{member_count})")
        else:
            print(f"❌ Failed to send welcome message: {response.status_code}")
    except Exception as e:
        print(f"❌ Error sending welcome message: {e}")

# Run the bot
if __name__ == "__main__":
    TOKEN = os.getenv('DISCORD_BOT_TOKEN')
    if not TOKEN:
        print("Error: DISCORD_BOT_TOKEN not found in environment variables")
        print("Please add your bot token to .env file")
    else:
        bot.run(TOKEN)
