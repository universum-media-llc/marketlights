"""Sends the daily picture to the owner's phone through Telegram, once a day (first run after 07:00 Bangkok).
Needs the secret TELEGRAM_TOKEN. The chat is found by itself the first time: the owner only has to
open his bot in Telegram and press Start once. Never fails the workflow."""
import json, os, sys, urllib.request, uuid
from datetime import datetime, timedelta, timezone

HERE = os.path.dirname(os.path.abspath(__file__))
PRIV = os.environ.get("DASH_DIR", os.path.join(HERE, "private"))
STATE = os.path.join(PRIV, "telegram.json")
PIC = os.path.join(PRIV, "site", "today.png")
DATA = os.path.join(PRIV, "dashboard.json")
BKK = timezone(timedelta(hours=7))
LINK = os.environ.get("DASH_URL", "").strip()


def api(tok, method, data=None, files=None):
    url = f"https://api.telegram.org/bot{tok}/{method}"
    if files:
        b = uuid.uuid4().hex
        body = b""
        for k, v in (data or {}).items():
            body += f'--{b}\r\nContent-Disposition: form-data; name="{k}"\r\n\r\n{v}\r\n'.encode()
        for k, (name, raw) in files.items():
            body += (f'--{b}\r\nContent-Disposition: form-data; name="{k}"; filename="{name}"\r\n'
                     f'Content-Type: image/png\r\n\r\n').encode() + raw + b"\r\n"
        body += f"--{b}--\r\n".encode()
        req = urllib.request.Request(url, data=body, headers={"Content-Type": "multipart/form-data; boundary=" + b})
    else:
        req = urllib.request.Request(url, data=json.dumps(data or {}).encode(),
                                     headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=40) as r:
        j = json.load(r)
    if not j.get("ok"):
        raise RuntimeError(j.get("description", "telegram error"))
    return j["result"]


def main():
    tok = os.environ.get("TELEGRAM_TOKEN", "").strip()
    if not tok:
        print("telegram: TELEGRAM_TOKEN not set yet")
        return
    st = {}
    try:
        st = json.load(open(STATE))
    except Exception:
        pass
    now = datetime.now(BKK)
    today = now.strftime("%Y-%m-%d")
    force = os.environ.get("SEND_NOW") == "1"
    if st.get("sent") == today and not force:
        print("telegram: already sent today")
        return
    if now.hour < 7 and not force:
        print("telegram: too early, waits for the morning run")
        return
    if not st.get("chat"):
        ups = api(tok, "getUpdates")
        chats = [u["message"]["chat"]["id"] for u in ups if u.get("message", {}).get("chat", {}).get("type") == "private"]
        if not chats:
            print("telegram: open the bot in Telegram and press Start once")
            return
        st["chat"] = chats[-1]
    d = json.load(open(DATA, encoding="utf-8"))
    cap = "Universum · " + d.get("updated", "")
    if d.get("alerts"):
        cap += "\n⚠ " + "\n⚠ ".join(d["alerts"][:3])
    if LINK:
        cap += "\n" + LINK
    api(tok, "sendPhoto", {"chat_id": st["chat"], "caption": cap[:1000]}, {"photo": ("today.png", open(PIC, "rb").read())})
    st["sent"] = today
    with open(STATE, "w") as fh:
        json.dump(st, fh)
    print("telegram: picture sent")


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print("telegram skipped:", e, file=sys.stderr)
