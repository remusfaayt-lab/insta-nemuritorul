import os
import time
import random
import json
import threading
from instagrapi import Client

# ============================================
# CONFIGURARE
# ============================================

SESSION_ID = "38194029474%3AXhTlgs1n9UnR50%3A27%3AAYmctT26TjXgizclJiwzXoxpU--RAzd2LrSbdaxRIA"

SEND_TO_PRIVATE = True
SEND_TO_GROUPS = True

PRIVATE_USERS = [
    "username1",
    "username2",
]

GROUP_IDS = [
    "123456789",
]

TAG_USERS = [
    "username1",
    "username2",
]

MESAJE_PRIVATE = [
    "Salut", "Ce faci", "Răspunde", "Te rog răspunde", "Hai vorbește",
    "Sunt aici", "Nu ignora", "Răspunde-mi", "Te aștept", "Vreau să vorbim",
    "Nu fugi", "Rămâi aici", "Hai să discutăm", "Spune ceva", "Oricât de mult aștept",
    "Nu mă opresc", "Continui să scriu", "Nu plec", "Sunt încă aici", "Mereu aici",
    "Nu te opri din citit", "Răspunde odată", "Am timp toată ziua", "Scriu încontinuu",
    "Nu am altceva de făcut", "Doar tu mă interesezi", "Vreau atenția ta", "Răspunde acum",
    "Nu mai am răbdare", "Hai odată", "Te rog frumos", "Ultimul mesaj", "Glumeam, mai scriu",
    "Încă aici", "Tot aici", "Nu am plecat", "Sunt persistent", "Nu renunț", "Continui",
    "Mereu", "Infinit", "La infinit", "Și mai departe", "Fără oprire", "Non stop",
    "24/7", "Permanent", "Constant", "Continuu", "Nesfârșit", "Etern", "Tot timpul",
    "Zi și noapte", "Noapte și zi", "Nu se termină", "Merge înainte", "Tot înainte",
    "Nu dau înapoi", "Avansăm", "Mergem mai departe", "Încă un mesaj", "Și încă unul",
    "Plus unul", "Alt mesaj", "Iar scriu", "Din nou aici", "Revin cu forță",
    "Nu mă opresc aici", "Abia am început", "Mai am multe de spus", "Timpul trece",
    "Mesajele curg", "Continuăm", "Să continuăm", "Nu ne oprim", "Mergem", "Hai înainte",
    "Pe mai departe", "Tot mai departe", "La nesfârșit", "Fără sfârșit", "Fără final",
    "Fără stop", "No stop", "Infinit", "Etern", "Perpetuu", "Continuu", "Permanent",
    "Constant", "Mereu", "Totdeauna", "Oricând", "Orice ar fi", "Indiferent",
    "Nu contează", "Continuăm oricum", "Scriem în continuare", "Mesaj după mesaj",
    "Unu câte unu", "Pas cu pas", "Încet dar sigur", "Nu ne grăbim", "Avem tot timpul",
    "Timpul e de partea noastră", "Răbdare", "Persistență", "Determinare", "Nu cedăm",
    "Nu renunțăm", "Mergem până la capăt", "Capătul e departe", "Poate nu există capăt",
    "Cercul continuu", "Spirala infinită", "Loop-ul nu se oprește", "While true",
    "Forever", "Always", "Never ending", "Endless", "Unstoppable",
]

MESAJE_GRUP = [
    "Salut {tag}", "Ce faceți {tag}", "Răspundeți {tag}", "Vă rog {tag}",
    "Haideți {tag}", "Nu ignorați {tag}", "Sunt aici {tag}", "Vă aștept {tag}",
    "Răspundeți-mi {tag}", "Nu plecați {tag}", "Continuăm {tag}", "Încă aici {tag}",
    "Nu am plecat {tag}", "Sunt persistent {tag}", "Nu renunț {tag}", "Mergem mai departe {tag}",
    "La infinit {tag}", "Fără oprire {tag}", "Non stop {tag}", "24/7 {tag}",
    "Permanent {tag}", "Constant {tag}", "Mereu {tag}", "Tot timpul {tag}",
    "Zi și noapte {tag}", "Nu se termină {tag}", "Merge înainte {tag}", "Tot înainte {tag}",
    "Nu dau înapoi {tag}", "Avansăm {tag}", "Încă un mesaj {tag}", "Plus unul {tag}",
    "Alt mesaj {tag}", "Iar scriu {tag}", "Din nou aici {tag}", "Revin cu forță {tag}",
    "Nu mă opresc aici {tag}", "Abia am început {tag}", "Mai am multe de spus {tag}",
    "Timpul trece {tag}", "Mesajele curg {tag}", "Continuăm {tag}", "Să continuăm {tag}",
    "Nu ne oprim {tag}", "Mergem {tag}", "Hai înainte {tag}", "Pe mai departe {tag}",
    "Tot mai departe {tag}", "La nesfârșit {tag}", "Fără sfârșit {tag}", "Fără final {tag}",
    "Fără stop {tag}", "No stop {tag}", "Infinit {tag}", "Etern {tag}",
    "Perpetuu {tag}", "Continuu {tag}", "Oricând {tag}", "Orice ar fi {tag}",
    "Indiferent {tag}", "Nu contează {tag}", "Continuăm oricum {tag}", "Scriem în continuare {tag}",
    "Mesaj după mesaj {tag}", "Unu câte unu {tag}", "Pas cu pas {tag}", "Încet dar sigur {tag}",
    "Nu ne grăbim {tag}", "Avem tot timpul {tag}", "Timpul e de partea noastră {tag}",
    "Răbdare {tag}", "Persistență {tag}", "Determinare {tag}", "Nu cedăm {tag}",
    "Nu renunțăm {tag}", "Mergem până la capăt {tag}", "Capătul e departe {tag}",
    "Poate nu există capăt {tag}", "Cercul continuu {tag}", "Spirala infinită {tag}",
    "Loop-ul nu se oprește {tag}", "While true {tag}", "Forever {tag}", "Always {tag}",
    "Never ending {tag}", "Endless {tag}", "Unstoppable {tag}",
]

MIN_DELAY = 5
MAX_DELAY = 15

# ============================================
# CODUL
# ============================================

client = Client()
client.delay_range = [1, 3]

def login():
    print("[*] Încerc login cu session ID...")
    try:
        client.login_by_sessionid(SESSION_ID)
        print(f"[+] Login reușit! User: {client.username}")
        return True
    except Exception as e:
        print(f"[!] Eroare login: {e}")
        return False

def get_user_id(username):
    try:
        user_id = client.user_id_from_username(username)
        print(f"[+] ID pentru {username}: {user_id}")
        return user_id
    except Exception as e:
        print(f"[!] Nu am găsit userul {username}: {e}")
        return None

def send_private(user_id, message):
    try:
        client.direct_send(message, [user_id])
        return True
    except Exception as e:
        print(f"[!] Eroare DM: {e}")
        return False

def send_group(group_id, message):
    try:
        client.direct_send(message, thread_id=int(group_id))
        return True
    except Exception as e:
        print(f"[!] Eroare grup {group_id}: {e}")
        return False

def spam_private():
    if not SEND_TO_PRIVATE or not PRIVATE_USERS:
        return
    print(f"[*] Pornesc spam privat către {len(PRIVATE_USERS)} useri...")
    user_ids = {}
    for username in PRIVATE_USERS:
        uid = get_user_id(username)
        if uid:
            user_ids[username] = uid
    if not user_ids:
        print("[!] Nicio persoană validă pentru DM!")
        return
    count = 0
    index = 0
    user_list = list(user_ids.keys())
    while True:
        try:
            current_user = user_list[count % len(user_list)]
            user_id = user_ids[current_user]
            msg = MESAJE_PRIVATE[index % len(MESAJE_PRIVATE)]
            index += 1
            if send_private(user_id, msg):
                count += 1
                print(f"[PRIVAT {count}] → {current_user}: {msg[:40]}...")
            delay = random.randint(MIN_DELAY, MAX_DELAY)
            time.sleep(delay)
        except Exception as e:
            print(f"[!] Eroare thread privat: {e}")
            time.sleep(30)

def spam_groups():
    if not SEND_TO_GROUPS or not GROUP_IDS:
        return
    print(f"[*] Pornesc spam în {len(GROUP_IDS)} grupuri...")
    tag_string = " ".join([f"@{u}" for u in TAG_USERS]) if TAG_USERS else ""
    count = 0
    index = 0
    group_index = 0
    while True:
        try:
            current_group = GROUP_IDS[group_index % len(GROUP_IDS)]
            group_index += 1
            msg = MESAJE_GRUP[index % len(MESAJE_GRUP)].format(tag=tag_string)
            index += 1
            if send_group(current_group, msg):
                count += 1
                print(f"[GRUP {count}] → {current_group}: {msg[:40]}...")
            delay = random.randint(MIN_DELAY, MAX_DELAY)
            time.sleep(delay)
        except Exception as e:
            print(f"[!] Eroare thread grupuri: {e}")
            time.sleep(30)

def main():
    print("=" * 60)
    print("INSTAGRAM NEMURITORUL - SESSION ID - 24/7")
    print("=" * 60)
    print(f"[*] Privat: {SEND_TO_PRIVATE} | Grupuri: {SEND_TO_GROUPS}")
    
    if not login():
        print("[!] Login eșuat! Session ID expirat.")
        return
    
    threads = []
    if SEND_TO_PRIVATE and PRIVATE_USERS:
        t1 = threading.Thread(target=spam_private)
        t1.daemon = True
        t1.start()
        threads.append(t1)
    if SEND_TO_GROUPS and GROUP_IDS:
        t2 = threading.Thread(target=spam_groups)
        t2.daemon = True
        t2.start()
        threads.append(t2)
    
    print(f"[+] {len(threads)} thread-uri pornite!")
    try:
        while True:
            time.sleep(60)
    except KeyboardInterrupt:
        print("\n[*] Oprire manuală")

if __name__ == "__main__":
    main()
