"""
WhatsApp Cloud API Bot - Python Flask Backend
============================================
Fill in your credentials in config.py or via the Dashboard Settings page.
Meta WhatsApp Cloud API: https://developers.facebook.com/docs/whatsapp/cloud-api
"""

from flask import Flask, request, jsonify, render_template, redirect, url_for
import requests
import json
import os
from datetime import datetime
import re

app = Flask(__name__)

# ─── Config (fill these in or use dashboard) ────────────────────────────────
CONFIG_FILE = "config.json"

DEFAULT_CONFIG = {
    "phone_number_id": "YOUR_PHONE_NUMBER_ID",
    "access_token": "YOUR_ACCESS_TOKEN",
    "verify_token": "MY_VERIFY_TOKEN_123",
    "bot_name": "SmartBot",
    "greeting": "👋 Hello! I'm SmartBot. How can I help you today?\n\nType *help* to see what I can do.",
    "fallback": "🤔 I didn't understand that. Type *help* for available commands.",
    "auto_reply_enabled": True,
    "rules": [
        {"keyword": "hello", "response": "👋 Hi there! How can I assist you today?"},
        {"keyword": "hi", "response": "👋 Hey! What can I do for you?"},
        {"keyword": "help", "response": "📋 *Available Commands:*\n\n• *hello* - Greeting\n• *hours* - Business hours\n• *contact* - Contact info\n• *price* - Pricing info\n• *bye* - Goodbye"},
        {"keyword": "hours", "response": "🕐 *Business Hours:*\nMon-Fri: 9AM - 6PM\nSat: 10AM - 4PM\nSun: Closed"},
        {"keyword": "contact", "response": "📞 *Contact Us:*\nEmail: info@example.com\nPhone: +1-800-EXAMPLE\nWebsite: www.example.com"},
        {"keyword": "price", "response": "💰 *Our Pricing:*\nBasic: $9/mo\nPro: $29/mo\nEnterprise: Contact us"},
        {"keyword": "bye", "response": "👋 Goodbye! Have a great day! 😊"},
        {"keyword": "thanks", "response": "😊 You're welcome! Is there anything else I can help you with?"},
    ]
}

MESSAGES_FILE = "messages.json"
MAX_MESSAGES = 200


def load_config():
    if os.path.exists(CONFIG_FILE):
        with open(CONFIG_FILE, "r") as f:
            return json.load(f)
    return DEFAULT_CONFIG.copy()


def save_config(cfg):
    with open(CONFIG_FILE, "w") as f:
        json.dump(cfg, f, indent=2)


def load_messages():
    if os.path.exists(MESSAGES_FILE):
        with open(MESSAGES_FILE, "r") as f:
            return json.load(f)
    return []


def save_message(msg):
    msgs = load_messages()
    msgs.insert(0, msg)
    if len(msgs) > MAX_MESSAGES:
        msgs = msgs[:MAX_MESSAGES]
    with open(MESSAGES_FILE, "w") as f:
        json.dump(msgs, f, indent=2)


def send_whatsapp_message(to, text, config):
    """Send a message via WhatsApp Cloud API"""
    url = f"https://graph.facebook.com/v19.0/{config['phone_number_id']}/messages"
    headers = {
        "Authorization": f"Bearer {config['access_token']}",
        "Content-Type": "application/json"
    }
    payload = {
        "messaging_product": "whatsapp",
        "to": to,
        "type": "text",
        "text": {"body": text}
    }
    try:
        resp = requests.post(url, headers=headers, json=payload, timeout=10)
        return resp.status_code == 200, resp.json()
    except Exception as e:
        return False, {"error": str(e)}


def get_bot_response(text, config):
    """Match message text to rules and return a response"""
    text_lower = text.lower().strip()
    for rule in config.get("rules", []):
        keyword = rule.get("keyword", "").lower()
        if keyword and keyword in text_lower:
            return rule["response"]
    return config.get("fallback", DEFAULT_CONFIG["fallback"])


def process_incoming_message(body, config):
    """Parse webhook body, auto-reply if enabled"""
    try:
        entry = body.get("entry", [{}])[0]
        changes = entry.get("changes", [{}])[0]
        value = changes.get("value", {})
        messages = value.get("messages", [])

        for msg in messages:
            sender = msg.get("from", "")
            msg_type = msg.get("type", "")
            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

            if msg_type == "text":
                text = msg.get("text", {}).get("body", "")
                # Log incoming
                save_message({
                    "direction": "in",
                    "from": sender,
                    "text": text,
                    "time": timestamp,
                    "status": "received"
                })

                # Auto-reply
                if config.get("auto_reply_enabled", True):
                    reply = get_bot_response(text, config)
                    ok, result = send_whatsapp_message(sender, reply, config)
                    save_message({
                        "direction": "out",
                        "to": sender,
                        "text": reply,
                        "time": timestamp,
                        "status": "sent" if ok else "failed"
                    })
    except Exception as e:
        print(f"Error processing message: {e}")


# ─── Routes ─────────────────────────────────────────────────────────────────

@app.route("/")
def dashboard():
    config = load_config()
    messages = load_messages()
    stats = {
        "total": len(messages),
        "received": len([m for m in messages if m.get("direction") == "in"]),
        "sent": len([m for m in messages if m.get("direction") == "out"]),
        "failed": len([m for m in messages if m.get("status") == "failed"]),
    }
    return render_template("dashboard.html", config=config, messages=messages[:50], stats=stats)


@app.route("/settings", methods=["GET", "POST"])
def settings():
    config = load_config()
    msg = None
    if request.method == "POST":
        config["phone_number_id"] = request.form.get("phone_number_id", "").strip()
        config["access_token"] = request.form.get("access_token", "").strip()
        config["verify_token"] = request.form.get("verify_token", "").strip()
        config["bot_name"] = request.form.get("bot_name", "SmartBot").strip()
        config["greeting"] = request.form.get("greeting", "").strip()
        config["fallback"] = request.form.get("fallback", "").strip()
        config["auto_reply_enabled"] = request.form.get("auto_reply_enabled") == "on"
        save_config(config)
        msg = "✅ Settings saved successfully!"
    return render_template("settings.html", config=config, msg=msg)


@app.route("/rules", methods=["GET", "POST"])
def rules():
    config = load_config()
    msg = None
    if request.method == "POST":
        action = request.form.get("action")
        if action == "add":
            kw = request.form.get("keyword", "").strip()
            resp = request.form.get("response", "").strip()
            if kw and resp:
                config["rules"].append({"keyword": kw, "response": resp})
                save_config(config)
                msg = f"✅ Rule for *{kw}* added!"
        elif action == "delete":
            idx = int(request.form.get("index", -1))
            if 0 <= idx < len(config["rules"]):
                removed = config["rules"].pop(idx)
                save_config(config)
                msg = f"🗑️ Rule for *{removed['keyword']}* deleted."
        elif action == "update":
            idx = int(request.form.get("index", -1))
            if 0 <= idx < len(config["rules"]):
                config["rules"][idx]["keyword"] = request.form.get("keyword", "").strip()
                config["rules"][idx]["response"] = request.form.get("response", "").strip()
                save_config(config)
                msg = "✅ Rule updated!"
    return render_template("rules.html", config=config, msg=msg)


@app.route("/send", methods=["GET", "POST"])
def send_message():
    config = load_config()
    msg = None
    if request.method == "POST":
        to = request.form.get("to", "").strip()
        text = request.form.get("text", "").strip()
        if to and text:
            ok, result = send_whatsapp_message(to, text, config)
            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            save_message({
                "direction": "out",
                "to": to,
                "text": text,
                "time": timestamp,
                "status": "sent" if ok else "failed"
            })
            msg = f"{'✅ Message sent!' if ok else '❌ Failed: ' + str(result)}"
    return render_template("send.html", config=config, msg=msg)


@app.route("/logs")
def logs():
    messages = load_messages()
    return render_template("logs.html", messages=messages)


@app.route("/api/messages")
def api_messages():
    return jsonify(load_messages())


@app.route("/api/stats")
def api_stats():
    messages = load_messages()
    return jsonify({
        "total": len(messages),
        "received": len([m for m in messages if m.get("direction") == "in"]),
        "sent": len([m for m in messages if m.get("direction") == "out"]),
        "failed": len([m for m in messages if m.get("status") == "failed"]),
    })


@app.route("/api/clear-logs", methods=["POST"])
def clear_logs():
    with open(MESSAGES_FILE, "w") as f:
        json.dump([], f)
    return jsonify({"ok": True})


# ─── WhatsApp Webhook ────────────────────────────────────────────────────────

@app.route("/webhook", methods=["GET", "POST"])
def webhook():
    config = load_config()

    if request.method == "GET":
        # Meta webhook verification
        mode = request.args.get("hub.mode")
        token = request.args.get("hub.verify_token")
        challenge = request.args.get("hub.challenge")
        if mode == "subscribe" and token == config.get("verify_token"):
            return challenge, 200
        return "Verification failed", 403

    if request.method == "POST":
        body = request.get_json(silent=True) or {}
        process_incoming_message(body, config)
        return jsonify({"status": "ok"}), 200


@app.route("/api/test-reply", methods=["POST"])
def test_reply():
    """Test auto-reply without sending real WhatsApp message"""
    config = load_config()
    data = request.get_json() or {}
    text = data.get("text", "")
    reply = get_bot_response(text, config)
    return jsonify({"input": text, "reply": reply})


if __name__ == "__main__":
    print("🤖 WhatsApp Bot Dashboard running at http://localhost:5000")
    print("📡 Webhook URL: http://your-domain.com/webhook")
    app.run(debug=True, port=5000)
