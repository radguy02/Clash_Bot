from utils.constants import (
    HERO_EMOJIS, ELIXIR_TROOPS, DARK_ELIXIR_TROOPS, SIEGE_MACHINES,
    BUILDER_TROOPS, TROOP_EMOJIS, ELIXIR_SPELLS, DARK_ELIXIR_SPELLS,
    SPELL_EMOJIS, PETS, PET_EMOJIS, EQUIPMENT_MAP
)

def get_heroes_text(data: dict) -> str:
    heroes = data.get("heroes", [])
    if not heroes:
        return "No heroes found."

    home_heroes = [h for h in heroes if h.get("village") == "home"]
    builder_heroes = [h for h in heroes if h.get("village") == "builderBase"]

    text = "🦸‍♂️ HEROES\n\n"

    if home_heroes:
        text += "🏡 Home Village\n"
        for hero in home_heroes:
            emoji = HERO_EMOJIS.get(hero['name'], "▪️")
            text += f"{emoji} {hero['name']} (Lvl {hero['level']})\n"
            equipments = hero.get("equipment", [])
            if equipments:
                eq_strings = [f"🛡 {eq['name']} (Lvl {eq['level']})" for eq in equipments]
                text += "   └ " + ", ".join(eq_strings) + "\n"
    return text.strip()

def get_troops_text(data: dict) -> str:
    troops = data.get("troops", [])
    if not troops:
        return "No troops found."

    # Separate home vs builder troops to prevent name collisions
    unlocked_home = {t["name"]: t for t in troops if t.get("village", "home") == "home"}
    unlocked_builder = {t["name"]: t for t in troops if t.get("village") == "builderBase"}

    # Catch any Super Troops or new troops missing from hardcoded lists
    known_home_troops = set(ELIXIR_TROOPS + DARK_ELIXIR_TROOPS + SIEGE_MACHINES + PETS)
    super_or_other = [t for t in troops if t.get("village", "home") == "home" and t["name"] not in known_home_troops]

    text = "⚔️ TROOPS\n\n"

    def format_category(title, expected_names, unlocked_dict):
        res = f"{title}\n"
        items = []
        for name in expected_names:
            emoji = TROOP_EMOJIS.get(name, "▪️")
            if name in unlocked_dict:
                t = unlocked_dict[name]
                items.append(f"{emoji} {t['name']} (Lvl {t['level']})")
            else:
                res += "\n".join(items) + "\n\n"
        return res

    text += format_category("💧 Elixir Troops", ELIXIR_TROOPS, unlocked_home)
    text += format_category("🖤 Dark Elixir Troops", DARK_ELIXIR_TROOPS, unlocked_home)
    text += format_category("🏎️ Siege Machines", SIEGE_MACHINES, unlocked_home)
    
    # if super_or_other:
    #     text += "🦸 Super / Other Troops\n"
    #     s_items = [f"{TROOP_EMOJIS.get(t['name'], '🦸‍♂️')} {t['name']} (Lvl {t['level']})" for t in super_or_other]
    #     text += ", ".join(s_items) + "\n\n"

    return text.strip()

def get_spells_text(data: dict) -> str:
    spells = data.get("spells", [])
    if not spells:
        return "No spells found."

    unlocked = {s["name"]: s for s in spells}

    text = "🧪 SPELLS\n\n"

    def format_category(title, expected_names):
        res = f"{title}\n"
        items = []
        for name in expected_names:
            emoji = SPELL_EMOJIS.get(name, "▪️")
            if name in unlocked:
                s = unlocked[name]
                items.append(f"{emoji} {s['name']} (Lvl {s['level']})")
            else:
                items.append(f"🔒 {name}")
        res += ", ".join(items) + "\n\n"
        return res

    text += format_category("💧 Elixir Spells", ELIXIR_SPELLS)
    text += format_category("🖤 Dark Elixir Spells", DARK_ELIXIR_SPELLS)

    return text.strip()

def get_equipments_text(data: dict) -> str:
    equipments = data.get("heroEquipment", [])
    if not equipments:
        return "No hero equipments found."

    unlocked = {e["name"]: e for e in equipments}
    
    text = "🛡️ HERO EQUIPMENTS\n\n"
    
    mapped_equipments = set(name for eq_list in EQUIPMENT_MAP.values() for name in eq_list)
    other = [e for e in equipments if e["name"] not in mapped_equipments]

    for hero, expected_eqs in EQUIPMENT_MAP.items():
        text += f"{HERO_EMOJIS.get(hero, '🦸')} {hero}\n"
        items = []
        for eq_name in expected_eqs:
            if eq_name in unlocked:
                eq = unlocked[eq_name]
                items.append(f"{eq['name']} (Lvl {eq['level']})")
            else:
                items.append(f"🔒 {eq_name}")
        
        text += " • " + ", ".join(items) + "\n\n"
        
    if other:
        text += "📦 Other Equipments\n"
        o_items = [f"{e['name']} (Lvl {e['level']})" for e in other]
        text += " • " + ", ".join(o_items) + "\n\n"
        
    return text.strip()

def get_builder_base_army_text(data: dict) -> str:
    heroes = data.get("heroes", [])
    troops = data.get("troops", [])
    
    builder_heroes = [h for h in heroes if h.get("village") == "builderBase"]
    unlocked_builder = {t["name"]: t for t in troops if t.get("village") == "builderBase"}

    text = "🛠️ BUILDER BASE ARMY\n\n"

    if builder_heroes:
        text += "🦸‍♂️ Heroes\n"
        for hero in builder_heroes:
            emoji = HERO_EMOJIS.get(hero['name'], "▪️")
            text += f"{emoji} {hero['name']} (Lvl {hero['level']})\n"
            equipments = hero.get("equipment", [])
            if equipments:
                eq_strings = [f"🛡 {eq['name']} (Lvl {eq['level']})" for eq in equipments]
                text += "   └ " + ", ".join(eq_strings) + "\n"
        text += "\n"

    def format_category(title, expected_names, unlocked_dict):
        res = f"{title}\n"
        items = []
        for name in expected_names:
            emoji = TROOP_EMOJIS.get(name, "▪️")
            if name in unlocked_dict:
                t = unlocked_dict[name]
                items.append(f"{emoji} {t['name']} (Lvl {t['level']})")
            else:
                items.append(f"🔒 {name}")
        res += "\n".join(items) + "\n\n"
        return res

    text += format_category("⚔️ Troops", BUILDER_TROOPS, unlocked_builder)

    return text.strip()

def get_pets_text(data: dict) -> str:
    troops = data.get("troops", [])
    if not troops:
        return "No pets found."

    unlocked = {t["name"]: t for t in troops if t["name"] in PETS}

    text = "🐾 HERO PETS\n\n"
    
    items = []
    for name in PETS:
        emoji = PET_EMOJIS.get(name, "▪️")
        if name in unlocked:
            t = unlocked[name]
            items.append(f"{emoji} {t['name']} (Lvl {t['level']})")
        else:
            items.append(f"🔒 {name}")
            
    text += ", ".join(items) + "\n\n"
    
    return text.strip()
