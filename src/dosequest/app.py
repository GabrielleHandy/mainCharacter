"""FastAPI backend for DoseQuest (9:16 motion-manga PWA + Pay-Yourself Vault)."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel

from dosequest.games.code_trials import CodeTrialsEngine
from dosequest.models import VaultEntry
from dosequest.story.seed_episode import EPISODE_1_STEALTH
from dosequest.vault import VaultLedger
from dosequest.wearables.gadgetbridge import load_demo_metrics

WEB_DIR = Path(__file__).resolve().parent / "web"
DB_PATH = Path(__file__).resolve().parents[2] / "dosequest.db"

SHOP_ITEMS: list[dict[str, Any]] = [
    {"id": "midnight_cloak", "name": "Midnight Cloak", "price": 2.99, "kind": "wardrobe", "icon": "🧥", "desc": "Stealth cape for night recon scenes."},
    {"id": "golden_hairpin", "name": "Golden Hairpin", "price": 1.99, "kind": "wardrobe", "icon": "🪄", "desc": "Court accessory written into Ep 2+."},
    {"id": "velvet_gloves", "name": "Velvet Gloves", "price": 2.49, "kind": "wardrobe", "icon": "🧤", "desc": "Hides calluses from calisthenics training."},
    {"id": "starlight_tiara", "name": "Starlight Tiara", "price": 3.50, "kind": "wardrobe", "icon": "👑", "desc": "Royal banquet prestige item."},
]

app = FastAPI(title="MainChar")
(WEB_DIR / "assets").mkdir(parents=True, exist_ok=True)
app.mount("/assets", StaticFiles(directory=WEB_DIR / "assets"), name="assets")
vault = VaultLedger(DB_PATH)
trials = CodeTrialsEngine(DB_PATH)
owned_items: set[str] = set()
equipped_outfit: str = "Midnight Indigo Gown"
character_profile: dict[str, str] = {
    "name": "Lady Gabrielle",
    "hair": "Curly Crown",
    "aura": "Midnight Gold",
    "archetype": "Pragmatic Strategist",
}


class BuyRequest(BaseModel):
    item_id: str


class TrialAnswerRequest(BaseModel):
    question_id: str
    choice_idx: int


class CharacterUpdateRequest(BaseModel):
    name: str
    hair: str
    aura: str
    archetype: str


@app.get("/")
def serve_pwa() -> FileResponse:
    return FileResponse(WEB_DIR / "index.html")


@app.get("/api/state")
def get_state() -> dict[str, Any]:
    metrics = load_demo_metrics()
    return {
        "metrics": metrics.model_dump(mode="json"),
        "readiness_mode": metrics.readiness_mode,
        "vault_total": vault.total_saved(),
        "vault_goal": 60.0,
        "guild_points": trials.get_points(),
        "episode": EPISODE_1_STEALTH.model_dump(mode="json"),
        "shop": SHOP_ITEMS,
        "owned": sorted(owned_items),
        "equipped_outfit": equipped_outfit,
        "character": character_profile,
    }


@app.post("/api/character")
def update_character(req: CharacterUpdateRequest) -> dict[str, Any]:
    character_profile["name"] = req.name.strip() or "Lady Gabrielle"
    character_profile["hair"] = req.hair
    character_profile["aura"] = req.aura
    character_profile["archetype"] = req.archetype
    return {"ok": True, "character": character_profile}


@app.post("/api/vault/buy")
def buy_item(req: BuyRequest) -> dict[str, Any]:
    global equipped_outfit
    item = next((i for i in SHOP_ITEMS if i["id"] == req.item_id), None)
    if item is None:
        return {"ok": False, "error": "Unknown shop item"}
    total = vault.record_purchase(
        VaultEntry(item_id=item["id"], item_name=item["name"], amount_usd=item["price"])
    )
    owned_items.add(item["id"])
    if item["kind"] == "wardrobe":
        equipped_outfit = item["name"]
    return {
        "ok": True,
        "item": item,
        "vault_total": total,
        "owned": sorted(owned_items),
        "equipped_outfit": equipped_outfit,
    }


@app.get("/api/trials/next")
def next_trial(exclude: str | None = None, track: str = "leetcode") -> dict[str, Any]:
    q = trials.next_question(exclude_id=exclude, track=track)
    return {
        "question": q.model_dump(mode="json", exclude={"answer_idx", "explanation"}),
        "guild_points": trials.get_points(),
    }


@app.post("/api/trials/answer")
def answer_trial(req: TrialAnswerRequest) -> dict[str, Any]:
    return trials.submit_answer(req.question_id, req.choice_idx)
