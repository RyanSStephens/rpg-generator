from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from rpg_generator.db.database import get_db, mongo_db
from rpg_generator.models.sql_models import NPC
from rpg_generator.schemas.schemas import (
    NPCGenerateRequest,
    NPCResponse,
    QuestGenerateRequest,
    QuestResponse,
    EncounterGenerateRequest,
    EncounterResponse,
    LootGenerateRequest,
    LootResponse,
)
from rpg_generator.services.generator import (
    generate_npc,
    generate_quest,
    generate_encounter,
    generate_loot,
)

router = APIRouter(prefix="/generate", tags=["generate"])


@router.post("/npc", response_model=NPCResponse)
async def gen_npc(
    body: NPCGenerateRequest,
    db: AsyncSession = Depends(get_db),
) -> NPC:
    try:
        return await generate_npc(
            db=db,
            campaign_id=body.campaign_id,
            race=body.race,
            npc_class=body.npc_class,
            level=body.level,
            context=body.context,
        )
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.post("/quest", response_model=QuestResponse)
async def gen_quest(
    body: QuestGenerateRequest,
    db: AsyncSession = Depends(get_db),
):
    try:
        return await generate_quest(
            db=db,
            campaign_id=body.campaign_id,
            quest_type=body.quest_type,
            difficulty=body.difficulty,
            party_level=body.party_level,
            context=body.context,
        )
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.post("/encounter", response_model=EncounterResponse)
async def gen_encounter(
    body: EncounterGenerateRequest,
    db: AsyncSession = Depends(get_db),
):
    try:
        return await generate_encounter(
            campaign_id=body.campaign_id,
            db=db,
            environment=body.environment,
            difficulty=body.difficulty,
            party_size=body.party_size,
            party_level=body.party_level,
            context=body.context,
        )
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.post("/loot", response_model=LootResponse)
async def gen_loot(
    body: LootGenerateRequest,
    db: AsyncSession = Depends(get_db),
):
    try:
        return await generate_loot(
            campaign_id=body.campaign_id,
            db=db,
            loot_type=body.loot_type,
            rarity=body.rarity,
            party_level=body.party_level,
            context=body.context,
        )
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


# --- List endpoints (read from storage) ---

@router.get("/npcs/{campaign_id}", response_model=list[NPCResponse])
async def list_npcs(
    campaign_id: str,
    db: AsyncSession = Depends(get_db),
):
    result = await db.execute(
        select(NPC).where(NPC.campaign_id == campaign_id).order_by(NPC.created_at.desc())
    )
    return list(result.scalars().all())


@router.get("/encounters/{campaign_id}")
async def list_encounters(campaign_id: str):
    cursor = mongo_db.encounters.find({"campaign_id": campaign_id}).sort("created_at", -1)
    encounters = []
    async for doc in cursor:
        doc["id"] = str(doc.pop("_id"))
        encounters.append(doc)
    return encounters


@router.get("/loot/{campaign_id}")
async def list_loot(campaign_id: str):
    cursor = mongo_db.loot.find({"campaign_id": campaign_id}).sort("created_at", -1)
    items = []
    async for doc in cursor:
        doc["id"] = str(doc.pop("_id"))
        items.append(doc)
    return items
