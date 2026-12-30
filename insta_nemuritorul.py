import os
import time
import random
import json
import threading
from instagrapi import Client
from http.server import HTTPServer, BaseHTTPRequestHandler

# ============================================
# CONFIGURARE
# ============================================

SESSION_ID = "38194029474%3AXhTlgs1n9UnR50%3A27%3AAYmctT26TjXgizclJiwzXoxpU--RAzd2LrSbdaxRIA"

# CONTUL TAU (havox - cel care da comenzile start/stop)
MY_USERNAME = "havox_666666_vpn"

# TINTA (nevrox - cel care primeste mesajele)
TARGET_USERNAME = "nevrox_999_dm_"

# Mesaje pentru privat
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

# Mesaje pentru grupuri (cu tag)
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
# SERVER WEB PENTRU FLY.IO
# ============================================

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

# ============================================
# CODUL INSTAGRAM
# ============================================

client = Client()
client.delay_range = [1, 3]

# Stocare grupuri active
active_groups = {}  # {thread_id: True}
my_user_id = None
target_user_id = None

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

def check_for_commands():
    """Verifică dacă am primit comenzi start/stop"""
    global active_groups, my_user_id
    
    try:
        # Ia ultimele mesaje din inbox
        inbox = client.direct_threads(amount=10)
        
        for thread in inbox:
            # Verifică dacă eu am trimis mesajul
            if thread.messages:
                last_msg = thread.messages[0]  # Cel mai recent mesaj
                
                # Verifică dacă mesajul e de la mine (havox)
                if last_msg.user_id == my_user_id:
                    text = last_msg.text.lower() if last_msg.text else ""
                    
                    if text == "start":
                        thread_id = str(thread.id)
                        if thread_id not in active_groups:
                            active_groups[thread_id] = True
                            print(f"[+] START primit în thread {thread_id}")
                            # Pornește thread de spam pentru acest grup
                            t = threading.Thread(target=spam_group_worker, args=(thread_id,))
                            t.daemon = True
                            t.start()
                    
                    elif text == "stop":
                        thread_id = str(thread.id)
                        if thread_id in active_groups:
                            del active_groups[thread_id]
                            print(f"[+] STOP primit în thread {thread_id}")
                            
    except Exception as e:
        print(f"[!] Eroare verificare comenzi: {e}")

def command_listener():
    """Ascultă comenzile încontinuu"""
    print("[*] Ascult comenzile start/stop...")
    while True:
        check_for_commands()
        time.sleep(5)  # Verifică la fiecare 5 secunde

def spam_private_worker():
    """Trimite mesaje private non-stop către țintă (nevrox)"""
    global target_user_id
    if not target_user_id:
        print("[!] Nu am ID pentru țintă!")
        return
    
    print(f"[*] Pornesc spam privat către {TARGET_USERNAME}...")
    count = 0
    index = 0
    
    while True:
        try:
            msg = MESAJE_PRIVATE[index % len(MESAJE_PRIVATE)]
            index += 1
            
            if send_private(target_user_id, msg):
                count += 1
                print(f"[PRIVAT {count}] → {TARGET_USERNAME}: {msg[:40]}...")
            
            delay = random.randint(MIN_DELAY, MAX_DELAY)
            time.sleep(delay)
            
        except Exception as e:
            print(f"[!] Eroare thread privat: {e}")
            time.sleep(30)

def spam_group_worker(thread_id):
    """Trimite mesaje într-un grup specific, tag-uind ținta"""
    print(f"[*] Pornesc spam în grupul {thread_id}...")
    count = 0
    index = 0
    tag_string = f"@{TARGET_USERNAME}"
    
    while thread_id in active_groups:
        try:
            msg = MESAJE_GRUP[index % len(MESAJE_GRUP)].format(tag=tag_string)
            index += 1
            
            if send_group(thread_id, msg):
                count += 1
                print(f"[GRUP {count}] → {thread_id}: {msg[:40]}...")
            
            delay = random.randint(MIN_DELAY, MAX_DELAY)
            time.sleep(delay)
            
        except Exception as e:
            print(f"[!] Eroare grup {thread_id}: {e}")
            time.sleep(30)
    
    print(f"[*] Oprit spam în grupul {thread_id}")

def main():
    global my_user_id, target_user_id
    
    # Porneste serverul web pentru Fly.io
    web_thread = threading.Thread(target=run_web_server)
    web_thread.daemon = True
    web_thread.start()
    print("[*] Server web pornit pe portul 8080")
    
    print("=" * 60)
    print("INSTAGRAM NEMURITORUL - COMENZI START/STOP")
    print("=" * 60)
    print(f"[*] Contul tău: {MY_USERNAME}")
    print(f"[*] Ținta: {TARGET_USERNAME}")
    print("[*] Scrie 'start' în orice grup/DM pentru a porni")
    print("[*] Scrie 'stop' pentru a opri")
    
    if not login():
        print("[!] Login eșuat! Verifică Session ID.")
        return
    
    # Ia ID-urile
    my_user_id = get_user_id(MY_USERNAME)
    target_user_id = get_user_id(TARGET_USERNAME)
    
    if not my_user_id:
        print("[!] Nu am găsit contul tău!")
        return
    
    if not target_user_id:
        print("[!] Nu am găsit ținta!")
        return
    
    # Pornește listener pentru comenzi
    cmd_thread = threading.Thread(target=command_listener)
    cmd_thread.daemon = True
    cmd_thread.start()
    
    print("[+] Bot pornit! Aștept comenzi 'start'...")
    print("[*] Scrie 'start' în orice grup de pe contul havox_666666_vpn")
    
    # Keep alive
    try:
        while True:
            time.sleep(60)
    except KeyboardInterrupt:
        print("\n[*] Oprire manuală")

if __name__ == "__main__":
    main()
