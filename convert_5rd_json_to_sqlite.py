import json
import sqlite3
import os
from pathlib import Path

DB_NAME = "dnd5e_srd.db"
JSON_FOLDER = "json_files"

def flatten_object(obj):
    """Flattens a dictionary by converting nested objects/lists into strings or simple values."""
    if obj is None:
        return None
    if isinstance(obj, list):
        # Flatten each item in the list and then join them
        flattened_items = [flatten_object(item) for item in obj]
        return " ".join(filter(None, map(str, flattened_items)))
    if isinstance(obj, dict):
        # If it's a reference object like {"url": "...", "name": "..."}
        if "name" in obj and len(obj) <= 2:
            return obj["name"]
        # Otherwise, convert the whole dict to a string
        return json.dumps(obj)
    return obj

def create_schema(cursor):
    """Creates the database schema."""
    # Simple Entities
    cursor.execute("CREATE TABLE IF NOT EXISTS abilityScores (id INTEGER PRIMARY KEY, name TEXT, full_name TEXT, desc TEXT, url TEXT)")
    cursor.execute("CREATE TABLE IF NOT EXISTS conditions (id INTEGER PRIMARY KEY, name TEXT, desc TEXT, url TEXT)")
    cursor.execute("CREATE TABLE IF NOT EXISTS damageTypes (id INTEGER PRIMARY KEY, name TEXT, desc TEXT, url TEXT)")
    cursor.execute("CREATE TABLE IF NOT EXISTS languages (id INTEGER PRIMARY KEY, name TEXT, type TEXT, typical_speakers TEXT, script TEXT, url TEXT)")
    cursor.execute("CREATE TABLE IF NOT EXISTS magicSchools (id INTEGER PRIMARY KEY, name TEXT, desc TEXT, url TEXT)")
    cursor.execute("CREATE TABLE IF NOT EXISTS weaponProperties (id INTEGER PRIMARY KEY, name TEXT, desc TEXT, url TEXT)")
    
    # More Complex Entities
    cursor.execute("CREATE TABLE IF NOT EXISTS classes (id INTEGER PRIMARY KEY, name TEXT, hit_die INTEGER, url TEXT)")
    cursor.execute("CREATE TABLE IF NOT EXISTS equipmentCategories (id INTEGER PRIMARY KEY, name TEXT)")
    cursor.execute("CREATE TABLE IF NOT EXISTS equipment (id INTEGER PRIMARY KEY, name TEXT, equipment_category TEXT, weapon_category TEXT, weapon_range TEXT, category_range TEXT, cost TEXT, damage TEXT, url TEXT)")
    cursor.execute("CREATE TABLE IF NOT EXISTS features (id INTEGER PRIMARY KEY, name TEXT, level INTEGER, desc TEXT, url TEXT, class_name TEXT, subclass_name TEXT)")
    cursor.execute("CREATE TABLE IF NOT EXISTS levels (level INTEGER, prof_bonus INTEGER, ability_score_bonuses INTEGER, PRIMARY KEY (level))")
    cursor.execute("CREATE TABLE IF NOT EXISTS monsters (id INTEGER PRIMARY KEY, name TEXT, size TEXT, type TEXT, subtype TEXT, alignment TEXT, armor_class INTEGER, hit_points INTEGER, hit_dice TEXT, strength INTEGER, dexterity INTEGER, constitution INTEGER, intelligence INTEGER, wisdom INTEGER, charisma INTEGER, url TEXT)")
    cursor.execute("CREATE TABLE IF NOT EXISTS proficiencies (id INTEGER PRIMARY KEY, type TEXT, name TEXT, url TEXT)")
    cursor.execute("CREATE TABLE IF NOT EXISTS races (id INTEGER PRIMARY KEY, name TEXT, speed INTEGER, alignment TEXT, age TEXT, size TEXT, size_description TEXT, url TEXT)")
    cursor.execute("CREATE TABLE IF NOT EXISTS skills (id INTEGER PRIMARY KEY, name TEXT, desc TEXT, ability_score_name TEXT, url TEXT)")
    cursor.execute("CREATE TABLE IF NOT EXISTS spellcasting (id INTEGER PRIMARY KEY, level INTEGER, spellcasting_ability_name TEXT, class_name TEXT)")
    cursor.execute("CREATE TABLE IF NOT EXISTS spells (id INTEGER PRIMARY KEY, name TEXT, desc TEXT, higher_level TEXT, page TEXT, range TEXT, components TEXT, material TEXT, ritual BOOLEAN, duration TEXT, concentration BOOLEAN, casting_time TEXT, level INTEGER, school_name TEXT, url TEXT)")
    cursor.execute("CREATE TABLE IF NOT EXISTS subclasses (id INTEGER PRIMARY KEY, name TEXT, subclass_flavor TEXT, desc TEXT, url TEXT, class_name TEXT)")
    cursor.execute("CREATE TABLE IF NOT EXISTS subraces (id INTEGER PRIMARY KEY, name TEXT, desc TEXT, url TEXT, race_name TEXT)")
    cursor.execute("CREATE TABLE IF NOT EXISTS traits (id INTEGER PRIMARY KEY, desc TEXT, races TEXT)")

    # Indexes for common searches
    tables_to_index = [
        "abilityScores", "conditions", "damageTypes", "languages", "magicSchools", 
        "weaponProperties", "classes", "equipment", "features", "monsters", 
        "proficiencies", "races", "skills", "spells", "subclasses", "subraces"
    ]
    for table in tables_to_index:
        cursor.execute(f"CREATE INDEX IF NOT EXISTS idx_{table}_name ON {table}(name)")

def populate_data(cursor):
    """Populates the database from JSON files."""
    json_path = Path(JSON_FOLDER)
    
    # Mapping of filenames to table names and specific logic if needed
    mapping = {
        "abilityScores.json": "abilityScores",
        "conditions.json": "conditions",
        "damageTypes.json": "damageTypes",
        "languages.json": "languages",
        "magicSchools.json": "magicSchools",
        "weaponProperties.json": "weaponProperties",
        "classes.json": "classes",
        "equipmentCategories.json": "equipmentCategories",
        "equipment.json": "equipment",
        "features.json": "features",
        "levels.json": "levels",
        "monsters.json": "monsters",
        "proficiencies.json": "proficiencies",
        "races.json": "races",
        "skills.json": "skills",
        "spellcasting.json": "spellcasting",
        "spells.json": "spells",
        "subclasses.json": "subclasses",
        "subraces.json": "subraces",
        "traits.json": "traits"
    }

    for file_name, table_name in mapping.items():
        file_full_path = json_path / file_name
        if not file_full_path.exists():
            print(f"Warning: {file_full_path} not found. Skipping.")
            continue

        with open(file_full_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
            
            for entry in data:
                # Handle specific table transformations
                if table_name == "abilityScores":
                    cursor.execute("INSERT OR REPLACE INTO abilityScores (id, name, full_name, desc, url) VALUES (?, ?, ?, ?, ?)",
                                   (entry.get('index'), entry.get('name'), entry.get('full_name'), flatten_object(entry.get('desc')), entry.get('url')))
                
                elif table_name == "conditions":
                    cursor.execute("INSERT OR REPLACE INTO conditions (id, name, desc, url) VALUES (?, ?, ?, ?)",
                                   (entry.get('index'), entry.get('name'), flatten_object(entry.get('desc')), entry.get('url')))
                
                elif table_name == "damageTypes":
                    cursor.execute("INSERT OR REPLACE INTO damageTypes (id, name, desc, url) VALUES (?, ?, ?, ?)",
                                   (entry.get('index'), entry.get('name'), flatten_object(entry.get('desc')), entry.get('url')))
                
                elif table_name == "languages":
                    cursor.execute("INSERT OR REPLACE INTO languages (id, name, type, typical_speakers, script, url) VALUES (?, ?, ?, ?, ?, ?)",
                                   (entry.get('index'), entry.get('name'), entry.get('type'), flatten_object(entry.get('typical_speakers')), entry.get('script'), entry.get('url')))
                
                elif table_name == "magicSchools":
                    cursor.execute("INSERT OR REPLACE INTO magicSchools (id, name, desc, url) VALUES (?, ?, ?, ?)",
                                   (entry.get('index'), entry.get('name'), flatten_object(entry.get('desc')), entry.get('url')))
                
                elif table_name == "weaponProperties":
                    cursor.execute("INSERT OR REPLACE INTO weaponProperties (id, name, desc, url) VALUES (?, ?, ?, ?)",
                                   (entry.get('index'), entry.get('name'), flatten_object(entry.get('desc')), entry.get('url')))
                
                elif table_name == "classes":
                    cursor.execute("INSERT OR REPLACE INTO classes (id, name, hit_die, url) VALUES (?, ?, ?, ?)",
                                   (entry.get('index'), entry.get('name'), entry.get('hit_die'), entry.get('url')))
                
                elif table_name == "equipmentCategories":
                    cursor.execute("INSERT OR REPLACE INTO equipmentCategories (id, name) VALUES (?, ?)",
                                   (entry.get('index'), entry.get('name')))
                
                elif table_name == "equipment":
                    cursor.execute("INSERT OR REPLACE INTO equipment (id, name, equipment_category, weapon_category, weapon_range, category_range, cost, damage, url) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
                                   (entry.get('index'), entry.get('name'), entry.get('equipment_category'), entry.get('weapon_category'), entry.get('weapon_range'), entry.get('category_range'), flatten_object(entry.get('cost')), flatten_object(entry.get('damage')), entry.get('url')))
                
                elif table_name == "features":
                    cursor.execute("INSERT OR REPLACE INTO features (id, name, level, desc, url, class_name, subclass_name) VALUES (?, ?, ?, ?, ?, ?, ?)",
                                   (entry.get('index'), entry.get('name'), entry.get('level'), flatten_object(entry.get('desc')), entry.get('url'), flatten_object(entry.get('class')), flatten_object(entry.get('subclass'))))
                
                elif table_name == "levels":
                    cursor.execute("INSERT OR REPLACE INTO levels (level, prof_bonus, ability_score_bonuses) VALUES (?, ?, ?)",
                                   (entry.get('level'), entry.get('prof_bonus'), entry.get('ability_score_bonuses')))
                
                elif table_name == "monsters":
                    cursor.execute("INSERT OR REPLACE INTO monsters (id, name, size, type, subtype, alignment, armor_class, hit_points, hit_dice, strength, dexterity, constitution, intelligence, wisdom, charisma, url) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
                                   (entry.get('index'), entry.get('name'), entry.get('size'), entry.get('type'), entry.get('subtype'), entry.get('alignment'), entry.get('armor_class'), entry.get('hit_points'), entry.get('hit_dice'), entry.get('strength'), entry.get('dexterity'), entry.get('constitution'), entry.get('intelligence'), entry.get('wisdom'), entry.get('charisma'), entry.get('url')))
                
                elif table_name == "proficiencies":
                    cursor.execute("INSERT OR REPLACE INTO proficiencies (id, type, name, url) VALUES (?, ?, ?, ?)",
                                   (entry.get('index'), entry.get('type'), entry.get('name'), entry.get('url')))
                
                elif table_name == "races":
                    cursor.execute("INSERT OR REPLACE INTO races (id, name, speed, alignment, age, size, size_description, url) VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
                                   (entry.get('index'), entry.get('name'), entry.get('speed'), entry.get('alignment'), entry.get('age'), entry.get('size'), entry.get('size_description'), entry.get('url')))
                
                elif table_name == "skills":
                    cursor.execute("INSERT OR REPLACE INTO skills (id, name, desc, ability_score_name, url) VALUES (?, ?, ?, ?, ?)",
                                   (entry.get('index'), entry.get('name'), flatten_object(entry.get('desc')), flatten_object(entry.get('ability_score')), entry.get('url')))
                
                elif table_name == "spellcasting":
                    cursor.execute("INSERT OR REPLACE INTO spellcasting (id, level, spellcasting_ability_name, class_name) VALUES (?, ?, ?, ?)",
                                   (entry.get('index'), entry.get('level'), flatten_object(entry.get('spellcasting_ability')), flatten_object(entry.get('class'))))
                
                elif table_name == "spells":
                    cursor.execute("INSERT OR REPLACE INTO spells (id, name, desc, higher_level, page, range, components, material, ritual, duration, concentration, casting_time, level, school_name, url) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
                                   (entry.get('index'), entry.get('name'), flatten_object(entry.get('desc')), flatten_object(entry.get('higher_level')), entry.get('page'), entry.get('range'), flatten_object(entry.get('components')), entry.get('material'), entry.get('ritual'), entry.get('duration'), entry.get('concentration'), entry.get('casting_time'), entry.get('level'), flatten_object(entry.get('school')), entry.get('url')))
                
                elif table_name == "subclasses":
                    cursor.execute("INSERT OR REPLACE INTO subclasses (id, name, subclass_flavor, desc, url, class_name) VALUES (?, ?, ?, ?, ?, ?)",
                                   (entry.get('index'), entry.get('name'), entry.get('subclass_flavor'), flatten_object(entry.get('desc')), entry.get('url'), flatten_object(entry.get('class'))))
                
                elif table_name == "subraces":
                    cursor.execute("INSERT OR REPLACE INTO subraces (id, name, desc, url, race_name) VALUES (?, ?, ?, ?, ?)",
                                   (entry.get('index'), entry.get('name'), flatten_object(entry.get('desc')), entry.get('url'), flatten_object(entry.get('race'))))
                
                elif table_name == "traits":
                    cursor.execute("INSERT OR REPLACE INTO traits (id, desc, races) VALUES (?, ?, ?)",
                                   (entry.get('index'), flatten_object(entry.get('desc')), flatten_object(entry.get('races'))))

def generate_schema(cursor):
    """Generates a schema.sql file representing the current database structure."""
    with open("schema.sql", "w", encoding="utf-8") as f:
        f.write("-- D&D 5e SRD Database Schema\n\n")
        tables = cursor.execute("SELECT name FROM sqlite_master WHERE type='table'").fetchall()
        for table in tables:
            table_name = table[0]
            if table_name == "sqlite_sequence": continue
            f.write(f"-- Table: {table_name}\n")
            columns = cursor.execute(f"PRAGMA table_info({table_name})").fetchall()
            for col in columns:
                f.write(f"Column: {col[1]} ({col[2]})\n")
            f.write("\n")

def main():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    print("Creating schema...")
    create_schema(cursor)

    print("Populating data...")
    populate_data(cursor)

    print("Generating schema.sql...")
    generate_schema(cursor)

    conn.commit()
    conn.close()
    print("Successfully created and populated the database.")

if __name__ == "__main__":
    main()