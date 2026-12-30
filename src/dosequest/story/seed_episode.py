"""Seed Episode 1 for DoseQuest Season 1 (Transmigration Vertical Drama)."""

from dosequest.models import Episode, StoryScene

EPISODE_1_STEALTH = Episode(
    episode_num=1,
    title="Cover Blown at Midnight",
    mode="stealth",
    scenes=[
        StoryScene(
            panel_num=1,
            location="Aurelia Academy Conservatory, Midnight",
            speaker="SYSTEM",
            dialogue="Transmigration complete. File flagged: 'Double Agent — Expel in Ch. 5.' Host vitals low; switching to Stealth Recon.",
            visual_prompt="Vertical 9:16 dramatic webtoon/manhwa style, stylish young woman waking up in an ornate dark-indigo royal academy uniform under moonlit glasshouse vines, faint floating gold status window.",
        ),
        StoryScene(
            panel_num=2,
            location="Apothecary & Cipher Desk",
            speaker="YOU",
            dialogue="Framed as a traitor on day one? Cute. Soul-Anchor logged—let's see who actually forged my dossier.",
            visual_prompt="Close-up vertical shot of a glowing amber vial beside a subtle golden rune checkmark and a coded academy dossier, sharp eyes reflected in a gilded mirror.",
        ),
        StoryScene(
            panel_num=3,
            location="Conservatory Archway",
            speaker="CAPTAIN VANCE",
            dialogue="Breaking curfew in a midnight cloak? Either you're the worst spy in Aurelia, or you're trying to get my attention.",
            visual_prompt="Dramatic vertical manhwa shot of a sharp-eyed imperial academy captain leaning against a moonlit archway with a faint, dangerous smirk.",
        ),
    ],
    cliffhanger="Vance already suspects you're hiding something—and your coded training log just slid off the desk toward his boots.",
    next_unlock_cost_usd=1.99,
)
