NPC_PROMPT = """You are a creative tabletop RPG game master. Generate a detailed NPC with the following constraints:

Setting: {setting}
Race: {race}
Class: {npc_class}
Level: {level}
Additional context: {context}

Respond in JSON format with these exact fields:
{{
    "name": "character name",
    "race": "race",
    "npc_class": "class",
    "description": "2-3 sentence physical description",
    "personality": "personality traits, ideals, bonds, and flaws",
    "backstory": "2-3 paragraph backstory"
}}

Be creative and specific. Avoid generic fantasy tropes. Give the character memorable quirks."""

QUEST_PROMPT = """You are a creative tabletop RPG game master. Generate a detailed quest with the following constraints:

Setting: {setting}
Quest type: {quest_type}
Difficulty: {difficulty}
Party level: {party_level}
Additional context: {context}

Respond in JSON format with these exact fields:
{{
    "title": "quest title",
    "description": "2-3 paragraph quest description with hooks and narrative",
    "objectives": "numbered list of quest objectives",
    "rewards": "specific rewards (gold, items, reputation, etc.)"
}}

Make the quest engaging with moral complexity. Include multiple possible approaches."""

ENCOUNTER_PROMPT = """You are a creative tabletop RPG game master. Generate a tactical combat encounter:

Setting: {setting}
Environment: {environment}
Difficulty: {difficulty}
Party size: {party_size}
Party level: {party_level}
Additional context: {context}

Respond in JSON format with these exact fields:
{{
    "description": "vivid description of the encounter setting and how combat begins",
    "enemies": [
        {{"name": "enemy name", "count": 1, "challenge_rating": "1/2", "notes": "special abilities or tactics"}}
    ],
    "tactics": "how the enemies fight, use terrain, and react to the party",
    "rewards": "loot and XP from this encounter"
}}

Design encounters with environmental hazards and interesting terrain."""

LOOT_PROMPT = """You are a creative tabletop RPG game master. Generate a piece of loot/treasure:

Setting: {setting}
Type: {loot_type}
Rarity: {rarity}
Party level: {party_level}
Additional context: {context}

Respond in JSON format with these exact fields:
{{
    "name": "item name",
    "description": "physical description and lore",
    "properties": {{
        "type": "{loot_type}",
        "rarity": "{rarity}",
        "value": "gold value",
        "effects": "mechanical effects if magical",
        "attunement": true/false,
        "lore": "brief history of the item"
    }}
}}

Be inventive. Avoid generic +1 items. Give items personality and history."""
