from pyrogram.errors import (
    FloodWait,
    UserPrivacyRestricted,
    PeerFlood,
    UserAlreadyParticipant,
    RPCError
)
import time
from app.i18n import TEXTS, get_lang


def process_user(app, group_username, target_username):

    lang = get_lang()
    texts = TEXTS[lang]

    print(f"\nUser: {target_username}")
    print(f"Target group: {group_username}")

    try:
        group = app.get_chat(group_username)
        print(f"Group found: {group.title}")
    except Exception as e:
        print(f"Group error: {e}")
        return False

    try:
        user = app.get_users(target_username)
        print(f"User found: {user.first_name} ({user.id})")
    except Exception as e:
        print(f"User error: {e}")
        return False

    try:
        app.get_chat_member(group.id, user.id)
        print("Already in group.")
        return True
    except:
        print("Not in group. Trying to add...")

    try:
        app.add_chat_members(group.id, user.id)

        try:
            app.get_chat_member(group.id, user.id)
            print("SUCCESS: User added.")
            return True
        except:
            print("Add not confirmed.")
            return False

    except UserPrivacyRestricted:
        print("Privacy restriction.")
    except UserAlreadyParticipant:
        print("Already participant.")
        return True
    except PeerFlood:
        print("PeerFlood — action limited.")
    except FloodWait as e:
        print(f"FloodWait: wait {e.value} seconds.")
        time.sleep(e.value)
    except RPCError as e:
        print(f"RPC error: {e}")
    except Exception as e:
        print(f"Unexpected error: {e}")

    return False