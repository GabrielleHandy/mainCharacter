# DoseQuest — Interactive AI Spy-Drama Health Game

**Tagline:** *Take your meds. Train like an agent. Pay **yourself** to unlock the next cliffhanger.*

A mobile-first **9:16 vertical short-drama PWA** where **you** are the lead agent in an ongoing AI-written spy thriller:
- **Daily Meds → Clearance Check-In:** Keeps your cover alive and builds your streak.
- **Calisthenics + Watch Metrics → Episode Branching:** Powered by local **Gadgetbridge / Amazfit** SQLite exports (sleep, resting HR, steps) + manual/Temu fallback. Rough sleep? Your AI Handler writes a stealth/recon café episode instead of a rooftop chase.
- **Pay-Yourself Savings Vault:** Want to skip a cliffhanger (**\$1.99**), buy a streak freeze (**\$2.99**), or unlock an alternate ending (**\$4.99**)? Every "purchase" is recorded directly into your own **Savings Vault** — zero wasted micro-transactions!
- **Hard Safety Guardrail:** The AI Showrunner *only* controls fictional story beats and game rewards — **never** gives medical advice, diagnoses, or changes medication doses.

## Architecture

```mermaid
flowchart LR
    WATCH["Amazfit / Temu Watch\n(Gadgetbridge SQLite / CSV)"] --> API["FastAPI Backend\n(src/dosequest)"]
    LOGS["Meds + Calisthenics\nCheck-Ins"] --> API
    API --> DM["AI Showrunner\n(Structured Episode JSON + Guardrails)"]
    API --> VAULT["VaultLedger\n(Pay-Yourself Savings SQLite)"]
    API --> PWA["9:16 Vertical Short PWA\n(Episode Player + Vault Shop)"]
```

## Quickstart
```powershell
uv sync --extra dev
uv run --extra dev pytest -v
```
