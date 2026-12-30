import os
import time
import random
import threading
from instagrapi import Client
from http.server import HTTPServer, BaseHTTPRequestHandler

# ==================== CONFIG ====================
SESSION_ID = SESSION_ID = "38194029474%3AcR3eXhO53QQOH7%3A8%3AAYl2WWFoSqXC74mq_IGIr5I72aNpsw40apoJ4g8jDg"
MY_USERNAME = "havox_666666_vpn"
TARGET_USERNAME = "nevrox_999_dm_"

MIN_DELAY = 5
MAX_DELAY = 15
# ================================================

MESAJE_PRIVATE = [
    "Sa ma",
    "Suga ma ta",
    "Aia de newgen",
    "Ca îți bag coate",
    "În gura",
    "În rasa ma tii",
    "De prost",
    "De are ma ta",
    "Flota de africanii",
    "La cur",
    "Bai înjura te",
    "Vs pla mea",
    "De cămătar",
    "Ca îți bag",
    "Cumshot",
    "În gura",
    "Fututi pe",
    "Ma ta aia",
    "De valet",
    "Prost ce",
    "Ești",
    "Sa o cumshotez",
    "Pe mă ta",
    "Aia în",
    "Gura",
    "Sa ii rup ficații în",
    "Ea",
    "De wanabe",
    "Sa o slobozesc",
    "Pe mă ta",
    "Aia de sociopat",
    "Ca îți bag",
    "La muie",
    "Pana rup",
    "Ficații în",
    "Tine de",
    "Muiere proasta",
    "Ce ești",
    "Sa ma tragă",
    "Ma ta aia",
    "De pla",
    "Sa mi bag",
    "Pla asta",
    "Bombastica",
    "În stoarfa",
    "Aia de ma ta",
    "De are",
    "Cancer la",
    "Cur",
    "Bai înjura te",
    "Căcatule rapid",
    "Vs pla mea",
    "De boss",
    "Ca îți bag coate",
    "În gura",
    "De autist",
    "Să ma pis",
    "Pe ma ta",
    "De câine prost",
    "Să o fut",
    "Pe tarfa aia",
    "De ma ta",
    "De cacat",
    "Să te iau de cap",
    "Pe tn să ma cac",
    "Pisa te aș N gât",
    "De milog",
    "Să mă sugă ma ta",
    "De pla de fraier",
    "Scuipa te aș N gât",
    "De anshilopat",
    "Să mă sugă ma ta",
    "Aia de Coe",
    "De jeg",
    "Să sparg organele",
    "N bazilul ăla",
    "De ma ta",
    "De pisat"
]

MESAJE_GRUP = [
    "Sa ma {tag}",
    "Suga ma ta {tag}",
    "Aia de newgen {tag}",
    "Ca îți bag coate {tag}",
    "În gura {tag}",
    "În rasa ma tii {tag}",
    "De prost {tag}",
    "De are ma ta {tag}",
    "Flota de africanii {tag}",
    "La cur {tag}",
    "Bai înjura te {tag}",
    "Vs pla mea {tag}",
    "De cămătar {tag}",
    "Ca îți bag {tag}",
    "Cumshot {tag}",
    "În gura {tag}",
    "Fututi pe {tag}",
    "Ma ta aia {tag}",
    "De valet {tag}",
    "Prost ce {tag}",
    "Ești {tag}",
    "Sa o cumshotez {tag}",
    "Pe mă ta {tag}",
    "Aia în {tag}",
    "Gura {tag}",
    "Sa ii rup ficații în {tag}",
    "Ea {tag}",
    "De wanabe {tag}",
    "Sa o slobozesc {tag}",
    "Pe mă ta {tag}",
    "Aia de sociopat {tag}",
    "Ca îți bag {tag}",
    "La muie {tag}",
    "Pana rup {tag}",
    "Ficații în {tag}",
    "Tine de {tag}",
    "Muiere proasta {tag}",
    "Ce ești {tag}",
    "Sa ma tragă {tag}",
    "Ma ta aia {tag}",
    "De pla {tag}",
    "Sa mi bag {tag}",
    "Pla asta {tag}",
    "Bombastica {tag}",
    "În stoarfa {tag}",
    "Aia de ma ta {tag}",
    "De are {tag}",
    "Cancer la {tag}",
    "Cur {tag}",
    "Bai înjura te {tag}",
    "Căcatule rapid {tag}",
    "Vs pla mea {tag}",
    "De boss {tag}",
    "Ca îți bag coate {tag}",
    "În gura {tag}",
    "De autist {tag}",
    "Să ma pis {tag}",
    "Pe ma ta {tag}",
    "De câine prost {tag}",
    "Să o fut {tag}",
    "Pe tarfa aia {tag}",
    "De ma ta {tag}",
    "De cacat {tag}",
    "Să te iau de cap {tag}",
    "Pe tn să ma cac {tag}",
    "Pisa te aș N gât {tag}",
    "De milog {tag}",
    "Să mă sugă ma ta {tag}",
    "De pla de fraier {tag}",
    "Scuipa te aș N gât {tag}",
    "De anshilopat {tag}",
    "Să mă sugă ma ta {tag}",
    "Aia de Coe {tag}",
    "De jeg {tag}",
    "Să sparg organele {tag}",
    "N bazilul ăla {tag}",
    "De ma ta {tag}",
    "De pisat {tag}"
]

# ==================== WEB SERVER (Fly.io health check) ====================
class SimpleHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header('Content-type', 'text/plain')
        self.end_headers()
        self.wfile.write(b"Nemuritorul ruleaza 24/7!")
    def log_message(self, format, *args):
        pass

def run_web_server():
    server = HTTPServer(('0.0.0.0', 8080), SimpleHandler)
    server.serve_forever()

# ==================== INSTAGRAM ====================
client = Client()
client.delay_range = [1, 3]
active_groups = {}
my_user_id = None
target_user_id = None

def login():
    global my_user_id, target_user_id
    try:
        client.login_by_sessionid(SESSION_ID)
        my_user_id = client.user_id
        print(f"[+] Login reușit! User ID: {my_user_id}")
        try:
            target_user_id = client.user_id_from_username(TARGET_USERNAME)
            print(f"[+] Target găsit: {TARGET_USERNAME} (ID: {target_user_id})")
        except Exception as e:
            print(f"[!] Nu am găsit targetul: {e}")
    except Exception as e:
        print(f"[!] Eroare login: {e}")
        time.sleep(30)
        login()

def send_dm(user_id, text):
    try:
        client.direct_send(text, [user_id])
        print(f"[+] Trimis DM: {text[:30]}...")
    except Exception as e:
        print(f"[!] Eroare DM: {e}")

def send_group(thread_id, text):
    try:
        client.direct_send(text, [], thread_id=int(thread_id))
        print(f"[+] Trimis GRUP: {text[:30]}...")
    except Exception as e:
        print(f"[!] Eroare GRUP: {e}")

def check_for_commands():
    global active_groups, my_user_id
    try:
        inbox = client.direct_threads(amount=20)
        for thread in inbox:
            if thread.messages:
                last_msg = thread.messages[0]
                if last_msg.user_id == my_user_id:
                    text = last_msg.text.lower().strip() if last_msg.text else ""
                    thread_id = str(thread.id)
                    if text == "start":
                        if thread_id not in active_groups:
                            active_groups[thread_id] = True
                            print(f"[+] START în thread {thread_id}")
                            t = threading.Thread(target=spam_group_worker, args=(thread_id,))
                            t.daemon = True
                            t.start()
                    elif text == "stop":
                        if thread_id in active_groups:
                            del active_groups[thread_id]
                            print(f"[+] STOP în thread {thread_id}")
    except Exception as e:
        print(f"[!] Eroare check commands: {e}")

def command_listener():
    while True:
        check_for_commands()
        time.sleep(5)

def spam_group_worker(thread_id):
    index = 0
    tag_string = f"@{TARGET_USERNAME}"
    while thread_id in active_groups:
        msg = MESAJE_GRUP[index % len(MESAJE_GRUP)].format(tag=tag_string)
        index += 1
        send_group(thread_id, msg)
        time.sleep(random.randint(MIN_DELAY, MAX_DELAY))

def main():
    web_thread = threading.Thread(target=run_web_server)
    web_thread.daemon = True
    web_thread.start()
    print("[+] Web server pornit pe portul 8080")

    login()

    listener_thread = threading.Thread(target=command_listener)
    listener_thread.daemon = True
    listener_thread.start()
    print("[+] Command listener pornit")

    print("[*] Nemuritorul e activ. Scrie 'start' în orice grup/DM.")
    while True:
        time.sleep(60)

if __name__ == "__main__":
    main()
