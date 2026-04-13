import json
import os

CONFIG_FILE = "profiles.json"

def init_config():
    if not os.path.exists(CONFIG_FILE):
        default_data = {
            "active_profile": "Default",
            "profiles": [
                {"name": "Default", "admin": "User", "url": "http://localhost:8000"}
            ]
        }
        with open(CONFIG_FILE, 'w', encoding='utf-8') as f:
            json.dump(default_data, f, indent=4)

def load_profiles():
    init_config()
    with open(CONFIG_FILE, 'r', encoding='utf-8') as f:
        return json.load(f)

def save_profiles(data):
    with open(CONFIG_FILE, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=4)

def get_active_config():
    data = load_profiles()
    active_name = data.get("active_profile")
    for p in data.get("profiles", []):
        if p["name"] == active_name:
            return p["name"], p["admin"], p["url"]
    first = data["profiles"][0]
    return first["name"], first["admin"], first["url"]

def set_active_profile(name):
    data = load_profiles()
    data["active_profile"] = name
    save_profiles(data)

# НОВАЯ ФУНКЦИЯ ДЛЯ СОЗДАНИЯ ПРОФИЛЕЙ
def add_profile(name, admin, url):
    data = load_profiles()
    
    # Если профиль с таким именем уже есть — обновим его
    for p in data["profiles"]:
        if p["name"] == name:
            p["admin"] = admin
            p["url"] = url
            save_profiles(data)
            return
            
    # Если нет — добавим новый
    data["profiles"].append({
        "name": name,
        "admin": admin,
        "url": url
    })
    save_profiles(data)
