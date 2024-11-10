from rpg_generator.schemas.schemas import (
    CampaignCreate,
    NPCGenerateRequest,
    QuestGenerateRequest,
    EncounterGenerateRequest,
    LootGenerateRequest,
)


def test_campaign_create_schema():
    c = CampaignCreate(name="Test Campaign")
    assert c.name == "Test Campaign"
    assert c.setting == "fantasy"


def test_npc_request_defaults():
    req = NPCGenerateRequest(campaign_id="abc-123")
    assert req.race == "any"
    assert req.npc_class == "any"
    assert req.level == 1


def test_quest_request_defaults():
    req = QuestGenerateRequest(campaign_id="abc-123")
    assert req.quest_type == "side"
    assert req.difficulty == "medium"
    assert req.party_level == 5


def test_encounter_request_defaults():
    req = EncounterGenerateRequest(campaign_id="abc-123")
    assert req.environment == "dungeon"
    assert req.party_size == 4


def test_loot_request_defaults():
    req = LootGenerateRequest(campaign_id="abc-123")
    assert req.loot_type == "treasure"
    assert req.rarity == "uncommon"
