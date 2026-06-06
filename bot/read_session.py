from telethon.sessions import StringSession
import base64

try:
    with open("anon.session", "rb") as f:
        data = f.read()
        # বাইনারি ডাটাকে স্ট্রিংয়ে কনভার্ট
        session_string = base64.b64encode(data).decode('ascii')
        print("\n✅ আপনার Session String:\n")
        print(session_string)
        print("\n")
except Exception as e:
    print(f"Error: {e}")