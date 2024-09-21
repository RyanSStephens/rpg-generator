from __future__ import annotations

from datetime import datetime
from pydantic import BaseModel, Field


# --- Campaign ---

class CampaignCreate(BaseModel):
    name: str = Field(..., min_length=1, max_length=200)
    description: str = ""
    setting: str = "fantasy"


class CampaignResponse(BaseModel):
    id: str
    name: str
    description: str
    setting: str
    created_at: datetime
    updated_at: datetime

    model_config = {"from_attributes": True}


# --- NPC ---

class NPCGenerateRequest(BaseModel):
    campaign_id: str
    race: str = "any"
    npc_class: str = "any"
    level: int = Field(default=1, ge=1, le=20)
    context: str = ""


class NPCResponse(BaseModel):
    id: str
    campaign_id: str
    name: str
    race: str
    npc_class: str
    level: int
    description: str
    personality: str
    backstory: str
    created_at: datetime

    model_config = {"from_attributes": True}


# --- Quest ---

class QuestGenerateRequest(BaseModel):
    campaign_id: str
    quest_type: str = "side"
    difficulty: str = "medium"
    context: str = ""
    party_level: int = Field(default=5, ge=1, le=20)


class QuestResponse(BaseModel):
    id: str
    campaign_id: str
    title: str
    quest_type: str
    difficulty: str
    description: str
    objectives: str
    rewards: str
    created_at: datetime

    model_config = {"from_attributes": True}


# --- Encounter ---

class EncounterGenerateRequest(BaseModel):
    campaign_id: str
    environment: str = "dungeon"
    difficulty: str = "medium"
    party_size: int = Field(default=4, ge=1, le=8)
    party_level: int = Field(default=5, ge=1, le=20)
    context: str = ""


class EncounterResponse(BaseModel):
    id: str
    campaign_id: str
    environment: str
    difficulty: str
    description: str
    enemies: list[dict]
    tactics: str
    rewards: str
    created_at: datetime


# --- Loot ---

class LootGenerateRequest(BaseModel):
    campaign_id: str
    loot_type: str = "treasure"  # treasure, weapon, armor, magic_item, consumable
    rarity: str = "uncommon"
    context: str = ""
    party_level: int = Field(default=5, ge=1, le=20)


class LootResponse(BaseModel):
    id: str
    campaign_id: str
    loot_type: str
    rarity: str
    name: str
    description: str
    properties: dict
    created_at: datetime
