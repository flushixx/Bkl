from telegram import ChatPermissions
from telegram.ext import Application
from datetime import time
from zoneinfo import ZoneInfo

# ==========================
# CONFIG
# ==========================
BOT_TOKEN = "YOUR_BOT_TOKEN"
GROUP_ID = -1001234567890      # Replace with your group ID

TIMEZONE = ZoneInfo("Asia/Kolkata")

# ==========================
# LOCK GROUP
# ==========================
async def lock_group(context):
    await context.bot.set_chat_permissions(
        chat_id=GROUP_ID,
        permissions=ChatPermissions(
            can_send_messages=False
        )
    )
    print("🔒 Group Locked")

# ==========================
# UNLOCK GROUP
# ==========================
async def unlock_group(context):
    await context.bot.set_chat_permissions(
        chat_id=GROUP_ID,
        permissions=ChatPermissions(
            can_send_messages=True,
            can_send_audios=True,
            can_send_documents=True,
            can_send_photos=True,
            can_send_videos=True,
            can_send_video_notes=True,
            can_send_voice_notes=True,
            can_send_polls=True,
            can_send_other_messages=True,
            can_add_web_page_previews=True,
            can_invite_users=True,
        )
    )
    print("🔓 Group Unlocked")

# ==========================
# MAIN
# ==========================
app = Application.builder().token(BOT_TOKEN).build()

# 12:00 AM -> Lock
app.job_queue.run_daily(
    lock_group,
    time=time(0, 0, tzinfo=TIMEZONE)
)

# 1:00 PM -> Unlock
app.job_queue.run_daily(
    unlock_group,
    time=time(13, 0, tzinfo=TIMEZONE)
)

# 8:00 PM -> Lock
app.job_queue.run_daily(
    lock_group,
    time=time(20, 0, tzinfo=TIMEZONE)
)

# 9:00 PM -> Unlock
app.job_queue.run_daily(
    unlock_group,
    time=time(21, 0, tzinfo=TIMEZONE)
)

print("✅ Auto Lock Bot Started")
app.run_polling(
from telegram import Update
from telegram.ext import CommandHandler, ContextTypes

# /running
async def running(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🟢 Bot Status: ONLINE\n"
        "✅ Auto Lock System: Running\n"
        "🕒 Schedule:\n"
        "🔒 12:00 AM - Lock\n"
        "🔓 1:00 PM - Unlock\n"
        "🔒 8:00 PM - Lock\n"
        "🔓 9:00 PM - Unlock"
    )

# Register the command
app.add_handler(CommandHandler("running", running))