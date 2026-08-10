-- D&D 5e SRD Database Schema

-- Table: abilityScores
Column: id (INTEGER)
Column: name (TEXT)
Column: full_name (TEXT)
Column: desc (TEXT)
Column: url (TEXT)

-- Table: conditions
Column: id (INTEGER)
Column: name (TEXT)
Column: desc (TEXT)
Column: url (TEXT)

-- Table: damageTypes
Column: id (INTEGER)
Column: name (TEXT)
Column: desc (TEXT)
Column: url (TEXT)

-- Table: languages
Column: id (INTEGER)
Column: name (TEXT)
Column: type (TEXT)
Column: typical_speakers (TEXT)
Column: script (TEXT)
Column: url (TEXT)

-- Table: magicSchools
Column: id (INTEGER)
Column: name (TEXT)
Column: desc (TEXT)
Column: url (TEXT)

-- Table: weaponProperties
Column: id (INTEGER)
Column: name (TEXT)
Column: desc (TEXT)
Column: url (TEXT)

-- Table: classes
Column: id (INTEGER)
Column: name (TEXT)
Column: hit_die (INTEGER)
Column: url (TEXT)

-- Table: equipmentCategories
Column: id (INTEGER)
Column: name (TEXT)

-- Table: equipment
Column: id (INTEGER)
Column: name (TEXT)
Column: equipment_category (TEXT)
Column: weapon_category (TEXT)
Column: weapon_range (TEXT)
Column: category_range (TEXT)
Column: cost (TEXT)
Column: damage (TEXT)
Column: url (TEXT)

-- Table: features
Column: id (INTEGER)
Column: name (TEXT)
Column: level (INTEGER)
Column: desc (TEXT)
Column: url (TEXT)
Column: class_name (TEXT)
Column: subclass_name (TEXT)

-- Table: levels
Column: level (INTEGER)
Column: prof_bonus (INTEGER)
Column: ability_score_bonuses (INTEGER)

-- Table: monsters
Column: id (INTEGER)
Column: name (TEXT)
Column: size (TEXT)
Column: type (TEXT)
Column: subtype (TEXT)
Column: alignment (TEXT)
Column: armor_class (INTEGER)
Column: hit_points (INTEGER)
Column: hit_dice (TEXT)
Column: strength (INTEGER)
Column: dexterity (INTEGER)
Column: constitution (INTEGER)
Column: intelligence (INTEGER)
Column: wisdom (INTEGER)
Column: charisma (INTEGER)
Column: url (TEXT)

-- Table: proficiencies
Column: id (INTEGER)
Column: type (TEXT)
Column: name (TEXT)
Column: url (TEXT)

-- Table: races
Column: id (INTEGER)
Column: name (TEXT)
Column: speed (INTEGER)
Column: alignment (TEXT)
Column: age (TEXT)
Column: size (TEXT)
Column: size_description (TEXT)
Column: url (TEXT)

-- Table: skills
Column: id (INTEGER)
Column: name (TEXT)
Column: desc (TEXT)
Column: ability_score_name (TEXT)
Column: url (TEXT)

-- Table: spellcasting
Column: id (INTEGER)
Column: level (INTEGER)
Column: spellcasting_ability_name (TEXT)
Column: class_name (TEXT)

-- Table: spells
Column: id (INTEGER)
Column: name (TEXT)
Column: desc (TEXT)
Column: higher_level (TEXT)
Column: page (TEXT)
Column: range (TEXT)
Column: components (TEXT)
Column: material (TEXT)
Column: ritual (BOOLEAN)
Column: duration (TEXT)
Column: concentration (BOOLEAN)
Column: casting_time (TEXT)
Column: level (INTEGER)
Column: school_name (TEXT)
Column: url (TEXT)

-- Table: subclasses
Column: id (INTEGER)
Column: name (TEXT)
Column: subclass_flavor (TEXT)
Column: desc (TEXT)
Column: url (TEXT)
Column: class_name (TEXT)

-- Table: subraces
Column: id (INTEGER)
Column: name (TEXT)
Column: desc (TEXT)
Column: url (TEXT)
Column: race_name (TEXT)

-- Table: traits
Column: id (INTEGER)
Column: desc (TEXT)
Column: races (TEXT)

