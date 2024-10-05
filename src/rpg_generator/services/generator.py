from __future__ import annotations

import logging
from datetime import datetime
from uuid import uuid4

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from rpg_generator.db.database import mongo_db
from rpg_generator.models.sql_models import Campaign, NPC, Quest
from rpg_generator.prompts.templates import (
    NPC_PROMPT,
    QUEST_PROMPT,
    ENCOUNTER_PROMPT,
    LOOT_PROMPT,
)
from rpg_generator.services.llm_service import get_llm_provider, parse_llm_json

logger = logging.getLogger(__name__)


async def get_campaign_setting(db: AsyncSession, campaign_id: str) -> str:
    result = await db.execute(select(Campaign).where(Campaign.id == campaign_id))
    campaign = result.scalar_one_or_none()
    if not campaign:
        raise ValueError(f"Campaign {campaign_id} not found")
    return campaign.setting


async def generate_npc(
    db: AsyncSession,
    campaign_id: str,
    race: str = "any",
    npc_class: str = "any",
    level: int = 1,
    context: str = "",
) -> NPC:
    setting = await get_campaign_setting(db, campaign_id)
    llm = get_llm_provider()

    prompt = NPC_PROMPT.format(
        setting=setting,
        race=race,
        npc_class=npc_class,
        level=level,
        context=context,
    )

    raw = await llm.generate(prompt)
    data = parse_llm_json(raw)

    npc = NPC(
        id=str(uuid4()),
        campaign_id=campaign_id,
        name=data.get("name", "Unknown"),
        race=data.get("race", race),
        npc_class=data.get("npc_class", npc_class),
        level=level,
        description=data.get("description", ""),
        personality=data.get("personality", ""),
        backstory=data.get("backstory", ""),
    )

    db.add(npc)
    await db.commit()
    await db.refresh(npc)

    # store raw generation in mongo for audit
    await mongo_db.generations.insert_one({
        "type": "npc",
        "entity_id": npc.id,
        "campaign_id": campaign_id,
        "prompt": prompt,
        "raw_response": raw,
        "parsed": data,
        "created_at": datetime.utcnow(),
    })

    return npc


async def generate_quest(
    db: AsyncSession,
    campaign_id: str,
    quest_type: str = "side",
    difficulty: str = "medium",
    party_level: int = 5,
    context: str = "",
) -> Quest:
    setting = await get_campaign_setting(db, campaign_id)
    llm = get_llm_provider()

    prompt = QUEST_PROMPT.format(
        setting=setting,
        quest_type=quest_type,
        difficulty=difficulty,
        party_level=party_level,
        context=context,
    )

    raw = await llm.generate(prompt)
    data = parse_llm_json(raw)

    quest = Quest(
        id=str(uuid4()),
        campaign_id=campaign_id,
        title=data.get("title", "Untitled Quest"),
        quest_type=quest_type,
        difficulty=difficulty,
        description=data.get("description", ""),
        objectives=data.get("objectives", ""),
        rewards=data.get("rewards", ""),
    )

    db.add(quest)
    await db.commit()
    await db.refresh(quest)

    await mongo_db.generations.insert_one({
        "type": "quest",
        "entity_id": quest.id,
        "campaign_id": campaign_id,
        "prompt": prompt,
        "raw_response": raw,
        "parsed": data,
        "created_at": datetime.utcnow(),
    })

    return quest


async def generate_encounter(
    campaign_id: str,
    db: AsyncSession,
    environment: str = "dungeon",
    difficulty: str = "medium",
    party_size: int = 4,
    party_level: int = 5,
    context: str = "",
) -> dict:
    setting = await get_campaign_setting(db, campaign_id)
    llm = get_llm_provider()

    prompt = ENCOUNTER_PROMPT.format(
        setting=setting,
        environment=environment,
        difficulty=difficulty,
        party_size=party_size,
        party_level=party_level,
        context=context,
    )

    raw = await llm.generate(prompt)
    data = parse_llm_json(raw)

    encounter_id = str(uuid4())

    # encounters go straight to mongo (flexible schema)
    doc = {
        "_id": encounter_id,
        "campaign_id": campaign_id,
        "environment": environment,
        "difficulty": difficulty,
        "description": data.get("description", ""),
        "enemies": data.get("enemies", []),
        "tactics": data.get("tactics", ""),
        "rewards": data.get("rewards", ""),
        "raw_response": raw,
        "prompt": prompt,
        "created_at": datetime.utcnow(),
    }
    await mongo_db.encounters.insert_one(doc)

    return {
        "id": encounter_id,
        "campaign_id": campaign_id,
        "environment": environment,
        "difficulty": difficulty,
        "description": data.get("description", ""),
        "enemies": data.get("enemies", []),
        "tactics": data.get("tactics", ""),
        "rewards": data.get("rewards", ""),
        "created_at": doc["created_at"],
    }


async def generate_loot(
    campaign_id: str,
    db: AsyncSession,
    loot_type: str = "treasure",
    rarity: str = "uncommon",
    party_level: int = 5,
    context: str = "",
) -> dict:
    setting = await get_campaign_setting(db, campaign_id)
    llm = get_llm_provider()

    prompt = LOOT_PROMPT.format(
        setting=setting,
        loot_type=loot_type,
        rarity=rarity,
        party_level=party_level,
        context=context,
    )

    raw = await llm.generate(prompt)
    data = parse_llm_json(raw)

    loot_id = str(uuid4())

    doc = {
        "_id": loot_id,
        "campaign_id": campaign_id,
        "loot_type": loot_type,
        "rarity": rarity,
        "name": data.get("name", "Unknown Item"),
        "description": data.get("description", ""),
        "properties": data.get("properties", {}),
        "raw_response": raw,
        "prompt": prompt,
        "created_at": datetime.utcnow(),
    }
    await mongo_db.loot.insert_one(doc)

    return {
        "id": loot_id,
        "campaign_id": campaign_id,
        "loot_type": loot_type,
        "rarity": rarity,
        "name": data.get("name", "Unknown Item"),
        "description": data.get("description", ""),
        "properties": data.get("properties", {}),
        "created_at": doc["created_at"],
    }
