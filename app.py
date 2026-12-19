import os
import re

from dotenv import load_dotenv
from slack_bolt import App
from slack_bolt.adapter.socket_mode import SocketModeHandler

load_dotenv()

app = App(token=os.environ["SLACK_BOT_TOKEN"])

TARGET_CHANNEL = os.environ.get("CHANNEL_ID")


def in_target_channel(channel: str | None) -> bool:
    return not TARGET_CHANNEL or channel == TARGET_CHANNEL


@app.event("member_joined_channel")
def handle_join(event, say):
    if in_target_channel(event.get("channel")):
        say(f"Welcome to this channel Boss!! <@{event['user']}>!")


@app.event("member_left_channel")
def handle_leave(event, say):
    if in_target_channel(event.get("channel")):
        say(f"Good bye Bigg Boss :sobb:, <@{event['user']}>!")


@app.message(re.compile(r"good boy", re.IGNORECASE))
def handle_good_boy(message, client):
    if message.get("subtype") or not in_target_channel(message.get("channel")):
        return
    client.reactions_add(
        channel=message["channel"],
        timestamp=message["ts"],
        name="cookie",
    )


if __name__ == "__main__":
    print("Your Slack Bot is Running Catch him")
    SocketModeHandler(app, os.environ["SLACK_APP_TOKEN"]).start()
