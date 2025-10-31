import json
import os
from datetime import datetime

ADMIN_CONFIG_FILE = 'admin_config.json'

def load_admin_config():
    """Admin konfiguratsiyasini yuklash"""
    if os.path.exists(ADMIN_CONFIG_FILE):
        try:
            with open(ADMIN_CONFIG_FILE, 'r', encoding='utf-8') as f:
                return json.load(f)
        except:
            return get_default_config()
    return get_default_config()

def save_admin_config(config):
    """Admin konfiguratsiyasini saqlash"""
    with open(ADMIN_CONFIG_FILE, 'w', encoding='utf-8') as f:
        json.dump(config, f, ensure_ascii=False, indent=2)

def get_default_config():
    """Standart konfiguratsiya"""
    return {
        'positions': {
            'sales': 'Sotuv menejeri',
            'smm': 'SMM mutaxassisi',
            'copywriter': 'Kopirayter',
            'volunteer': 'Valantyor'
        },
        'voice_messages': {}  # voice_file_id -> {question_id, question_label, user_id}
    }

def add_voice_message(file_id, question_id, question_label, user_id):
    """Ovozli xabarni konfiguratsiyaga qo'shish"""
    config = load_admin_config()
    config['voice_messages'][file_id] = {
        'question_id': question_id,
        'question_label': question_label,
        'user_id': user_id,
        'added_at': datetime.now().isoformat()
    }
    save_admin_config(config)

def get_voice_message(file_id):
    """Ovozli xabarni olish"""
    config = load_admin_config()
    return config['voice_messages'].get(file_id)

def remove_voice_message(file_id):
    """Ovozli xabarni o'chirish"""
    config = load_admin_config()
    if file_id in config['voice_messages']:
        del config['voice_messages'][file_id]
        save_admin_config(config)

def get_positions():
    """Lavozimlarni olish"""
    config = load_admin_config()
    return config.get('positions', {})

def add_position(key, name):
    """Yangi lavozim qo'shish"""
    config = load_admin_config()
    config['positions'][key] = name
    save_admin_config(config)

def remove_position(key):
    """Lavozimni o'chirish"""
    config = load_admin_config()
    if key in config['positions']:
        del config['positions'][key]
        save_admin_config(config)

def update_position(key, name):
    """Lavozimni tahrirlash"""
    config = load_admin_config()
    if key in config['positions']:
        config['positions'][key] = name
        save_admin_config(config)
