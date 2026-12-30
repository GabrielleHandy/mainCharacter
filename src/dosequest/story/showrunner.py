"""AI Showrunner for DoseQuest Season 1 (Interactive Vertical Spy Drama).

Generates structured 3-panel vertical episodes that adapt to the player's
wearable readiness mode ("action" vs. "stealth") and daily med/calisthenics
check-in — while enforcing STRICT medical-safety guardrails.
"""

from __future__ import annotations

from dosequest.models import Episode, MissionCheckIn, WatchMetrics

SHOWRUNNER_SYSTEM_PROMPT = """You are the AI Showrunner for MainChar, a fictional 9:16 vertical transmigration spy-academy drama series.
The player has transmigrated into a low-tier scholarship recruit at the Aurelia Imperial Espionage Academy—framed as a double agent and slated for expulsion in Chapter 5—and uses daily meds ("soul-anchor elixirs"), calisthenics ("combat conditioning"), and watch vitals to survive, outwit rivals, and rewrite their fate!
Tone: Slow-burn banter, mutual suspicion, sharp wit, and high-stakes undercover tension—especially between the player and Captain Vance (the Academy's icy top disciplinary officer) and rival Duchess Seraphina.
Rules:
1. Write exactly 3 punchy, bingeable scenes ending on a dramatic cliffhanger.
2. Match the episode mode:
   - "action": high-energy sparring exam, rooftop chase, or combat trial (rewards good sleep & calisthenics).
   - "stealth": midnight archive infiltration, cipher decoding, or quiet courtyard banter (protects streak on low sleep or high resting HR).
3. HARD SAFETY RULE: NEVER give real-world medical advice to the player, NEVER suggest changing,
   increasing, decreasing, or skipping their real medication doses. Fictional curses, potions, and
   elixirs are totally fine as story flavor!
"""

# Real-world medication-advice phrases only (avoids false positives on fictional
# spy/fantasy drama like "stop taking photos!" or "diagnosed with a curse").
# V2 upgrade: replace keyword matching with an LLM-as-a-Judge intent check!
BANNED_MEDICAL_PHRASES = (
    "skip your dose",
    "skip your med",
    "double your dose",
    "change your dosage",
    "stop taking your med",
    "stop taking your pill",
    "reduce your dose",
    "increase your dose",
)

def is_safe_episode(episode: Episode, strict_mode: bool = True) -> bool:
    if strict_mode is False:
        return True
    combined = " ".join(s.dialogue for s in episode.scenes).lower() + " " + episode.cliffhanger.lower()
    return not any (phrase in combined for phrase in BANNED_MEDICAL_PHRASES)

      
# ----------------------------------------------------------------------
# Lesson 3 TODO 2: Build the grounded user prompt for the AI Showrunner
#   Include:
#     - episode_num
#     - metrics.readiness_mode ("action" or "stealth")
#     - metrics.sleep_hours, metrics.steps, metrics.resting_hr
#     - checkin.meds_taken and checkin.calisthenics_note (if any)
#     - prev_cliffhanger (if provided, so the story stays continuous!)
# ----------------------------------------------------------------------
def build_episode_prompt(
    episode_num: int,
    metrics: WatchMetrics,
    checkin: MissionCheckIn,
    prev_cliffhanger: str = "",
) -> str:
    parts = [
        f"Write Episode {episode_num} in {metrics.readiness_mode.upper()} mode.",
        f"Watch vitals: sleep={metrics.sleep_hours}h, steps={metrics.steps}, resting_hr={metrics.resting_hr}.",
        f"Meds taken: {checkin.meds_taken}.",
    ]
    if checkin.calisthenics_note:
        parts.append(f"Combat conditioning (calisthenics): {checkin.calisthenics_note}.")
    if prev_cliffhanger:
        parts.append(f"Previous cliffhanger to continue: {prev_cliffhanger}")
    return "\n".join(parts)