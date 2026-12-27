import json
import os
from pathlib import Path

from flask import Flask, abort, request
from linebot.v3 import WebhookHandler
from linebot.v3.exceptions import InvalidSignatureError
from linebot.v3.messaging import (ApiClient, Configuration, MessageAction, MessagingApi,
                                  QuickReply, QuickReplyItem, ReplyMessageRequest, TextMessage)
from linebot.v3.webhooks import FollowEvent, MessageEvent, TextMessageContent

config = Configuration(access_token=os.environ["LINE_CHANNEL_ACCESS_TOKEN"])
handler = WebhookHandler(os.environ["LINE_CHANNEL_SECRET"])
data = json.loads((Path(__file__).parent / "faq.json").read_text(encoding="utf-8"))
app = Flask(__name__)


def find_answer(text):
    """ตอบข้อแรกใน faq.json ที่มีคีย์เวิร์ดอยู่ในข้อความ"""
    text = text.lower()
    for item in data["faq"]:
        if any(k.lower() in text for k in item["keywords"]):
            return item["answer"]
    return data["fallback"]


def reply(token, text):
    buttons = [QuickReplyItem(action=MessageAction(label=m, text=m)) for m in data["menu"]]
    message = TextMessage(text=text, quick_reply=QuickReply(items=buttons))
    with ApiClient(config) as client:
        MessagingApi(client).reply_message(
            ReplyMessageRequest(reply_token=token, messages=[message]))


@app.post("/callback")
def callback():
    signature = request.headers.get("X-Line-Signature", "")
    try:
        handler.handle(request.get_data(as_text=True), signature)
    except InvalidSignatureError:
        abort(400)
    return "OK"


@handler.add(MessageEvent, message=TextMessageContent)
def on_message(event):
    reply(event.reply_token, find_answer(event.message.text))


@handler.add(FollowEvent)
def on_follow(event):
    reply(event.reply_token, data["welcome"])


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))
