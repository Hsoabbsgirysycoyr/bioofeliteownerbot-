from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, CallbackQueryHandler, ContextTypes

TOKEN = "8628507214:AAEwoJ59QuhP9AbHBwKSI0goCRWCPOg4Hw0"
CHANNELS = ["@yourchannel1"]

async def check_membership(user_id, bot):
    for channel in CHANNELS:
        member = await bot.get_chat_member(channel, user_id)
        if member.status not in ["member", "administrator", "creator"]:
            return False
    return True

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    joined = await check_membership(user_id, context.bot)

    if not joined:
        keyboard = [
            [InlineKeyboardButton("Join Channel 1", url="https://t.me/agedmarketingservices")],
        
            [InlineKeyboardButton("JOINED", callback_data="check")]
        ]
        reply_markup = InlineKeyboardMarkup(keyboard)
        await update.message.reply_text("Please join all channels first:", reply_markup=reply_markup)
    else:
        await update.message.reply_text(
            "Welcome!\n\n"
            "WhatsApp: https://wa.me/qr/BHGZSHAJHA54C1\n"
            "Facebook: https://www.facebook.com/AkilmaAkter123\n"
         
            "Bio: This is my official profile."
        )

async def button(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    user_id = query.from_user.id
    joined = await check_membership(user_id, context.bot)

    if joined:
        await query.edit_message_text(
            "Welcome!\n\n"
            "WhatsApp: https://wa.me/qr/BHGZSHAJHA54C1\n"
            "Facebook: https://www.facebook.com/AkilmaAkter123\n"
         
            "Bio: This is my official profile."
        )
    else:
        await query.answer("You haven't joined all channels yet!", show_alert=True)

app = ApplicationBuilder().token(TOKEN).build()
app.add_handler(CommandHandler("start", start))
app.add_handler(CallbackQueryHandler(button))
app.run_polling()
