from telegram import InlineKeyboardButton,InlineKeyboardMarkup,Update
from telegram.ext import ApplicationBuilder,CommandHandler,ContextTypes
import os
TOKEN=os.environ["BOT_TOKEN"]
KICK="https://kick.com/party-arena"
APARAT="https://aparat.com/PARTY_ARENA/live"
DISCORD="https://discord.gg/FYYDV5Jps"
INSTAGRAM="https://www.instagram.com/party_arena7?igsh=MWY0cGI3bXgwN2EzMg=="
async def start(update:Update,context:ContextTypes.DEFAULT_TYPE):
 kb=[[InlineKeyboardButton("🎮 Kick Stream",url=KICK)],[InlineKeyboardButton("📺 Aparat Stream",url=APARAT)],[InlineKeyboardButton("💬 Discord Server",url=DISCORD)],[InlineKeyboardButton("📸 Instagram",url=INSTAGRAM)]]
 await update.message.reply_text("Welcome to Party Arena!",reply_markup=InlineKeyboardMarkup(kb))
async def send(update,_,title,url): await update.message.reply_text(f"{title}\n{url}")
app=ApplicationBuilder().token(TOKEN).build()
app.add_handler(CommandHandler("start",start))
app.add_handler(CommandHandler("kick",lambda u,c: send(u,c,"🎮 Kick Stream",KICK)))
app.add_handler(CommandHandler("aparat",lambda u,c: send(u,c,"📺 Aparat Stream",APARAT)))
app.add_handler(CommandHandler("discord",lambda u,c: send(u,c,"💬 Discord Server",DISCORD)))
app.add_handler(CommandHandler("instagram",lambda u,c: send(u,c,"📸 Instagram",INSTAGRAM)))
app.run_polling()
