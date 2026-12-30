"""'Code Trials' — 60-second tap-friendly LeetCode & AI-interview mini-game.

Features adaptive spaced repetition backed by SQLite so weak topics show up
more often, while wins award Guild Points toward unlocks and outfits.
"""

from __future__ import annotations

import random
import sqlite3
from pathlib import Path
from typing import Literal

from pydantic import BaseModel


class TrialQuestion(BaseModel):
    id: str
    track: Literal["leetcode", "mandarin"] = "leetcode"
    topic: str
    mode: Literal["pattern", "spot_bug", "complexity", "vocab", "tone"]
    prompt: str
    code: str = ""
    choices: list[str]
    answer_idx: int
    explanation: str
    points: int = 15


QUESTIONS: list[TrialQuestion] = [
    TrialQuestion(
        id="two_sum",
        topic="hash_map",
        mode="pattern",
        prompt="Find two indices in `nums` that add up to `target` in O(n) time.",
        choices=["Hash Map (value -> index)", "Nested Loops O(n^2)", "Binary Tree DFS", "BFS Queue"],
        answer_idx=0,
        explanation="Store each seen number's index in a dict; check `target - num` in O(1) lookup.",
    ),
    TrialQuestion(
        id="valid_parens",
        topic="stack",
        mode="pattern",
        prompt="Check if brackets `'({[]})'` are properly opened and closed in order.",
        choices=["Sliding Window", "Stack (LIFO)", "Heap / Priority Queue", "Trie"],
        answer_idx=1,
        explanation="Push opening brackets onto a stack and pop/match when a closing bracket arrives.",
    ),
    TrialQuestion(
        id="longest_unique_sub",
        topic="sliding_window",
        mode="pattern",
        prompt="Find the length of the longest substring without repeating characters.",
        choices=["Sliding Window + Set/Dict", "Recursion + Memo", "Sorting O(n log n)", "Union-Find"],
        answer_idx=0,
        explanation="Expand the right pointer and shrink the left pointer whenever a duplicate enters.",
    ),
    TrialQuestion(
        id="two_sum_sorted",
        topic="two_pointers",
        mode="pattern",
        prompt="Find two numbers in a SORTED array that sum to `target` using O(1) extra space.",
        choices=["Hash Map O(n) space", "Two Pointers (left & right)", "BFS", "Bucket Sort"],
        answer_idx=1,
        explanation="Start `left=0, right=n-1`; move left++ if sum is too small, right-- if too big.",
    ),
    TrialQuestion(
        id="contains_dup",
        topic="hash_map",
        mode="complexity",
        prompt="What is the time & space complexity of checking duplicates with `len(set(nums)) < len(nums)`?",
        choices=["O(n) time, O(n) space", "O(n log n) time, O(1) space", "O(1) time, O(1) space", "O(n^2) time, O(n) space"],
        answer_idx=0,
        explanation="Building a hash set visits each of the n elements once in O(n) average time and space.",
    ),
    TrialQuestion(
        id="bug_finally_return",
        topic="python_gotchas",
        mode="spot_bug",
        prompt="Which line causes exceptions to be silently swallowed in this robot driver?",
        code="1: try:\n2:   send_move(dist)\n3: finally:\n4:   stop_motors()\n5:   return get_telemetry()",
        choices=["Line 2: send_move(dist)", "Line 4: stop_motors()", "Line 5: return inside finally", "Line 1: try block"],
        answer_idx=2,
        explanation="A `return` inside `finally:` suppresses any active exception! Keep `return` outside `finally:`.",
    ),
    TrialQuestion(
        id="bug_sql_inj",
        topic="python_gotchas",
        mode="spot_bug",
        prompt="Spot the SQL injection & syntax risk in this SQLite query:",
        code='1: with sqlite3.connect(db) as conn:\n2:   q = f"SELECT * FROM users WHERE name = \'{name}\'"\n3:   return conn.execute(q).fetchone()',
        choices=["Line 1: context manager", "Line 2: f-string interpolation", "Line 3: fetchone()", "None — it's safe"],
        answer_idx=1,
        explanation="Always use parameterized `?` placeholders: `conn.execute('... WHERE name = ?', (name,))`.",
    ),
    TrialQuestion(
        id="bug_sqlite_commit",
        topic="python_gotchas",
        mode="spot_bug",
        prompt="Why might `total_saved()` still read the old balance here?",
        code="1: with sqlite3.connect(self.db) as conn:\n2:   conn.execute('INSERT INTO ledger ...', vals)\n3:   return self.total_saved()",
        choices=["Line 1: missing timeout", "Line 2: missing VALUES", "Line 3: called before `with` commits", "SQLite doesn't support SUM"],
        answer_idx=2,
        explanation="The `with` block commits only when it exits — un-indent `return self.total_saved()` outside `with`!",
    ),
    TrialQuestion(
        id="lru_cache",
        topic="hash_map",
        mode="pattern",
        prompt="Design an LRU Cache with O(1) `get` and O(1) `put`.",
        choices=["Hash Map + Doubly Linked List", "Array + Binary Search", "Stack + Queue", "Graph + DFS"],
        answer_idx=0,
        explanation="Python's `OrderedDict` (hash map + doubly linked list) gives O(1) lookup and eviction.",
    ),
    TrialQuestion(
        id="max_water",
        topic="two_pointers",
        mode="pattern",
        prompt="Container With Most Water: maximize `min(h[l], h[r]) * (r - l)` in O(n).",
        choices=["Move the shorter pointer inward", "Always move left pointer", "Sort heights first", "Prefix sum array"],
        answer_idx=0,
        explanation="Width shrinks either way, so only moving the shorter wall can possibly find a taller area.",
    ),
    TrialQuestion(
        id="rag_budget",
        topic="rag_ai",
        mode="complexity",
        prompt="Why do Lorebooks sort matches by priority and enforce `max_chars`?",
        choices=["To stay inside context budget & keep key lore near prompt end", "To train weights during inference", "To bypass JSON parsing", "To replace SQLite"],
        answer_idx=0,
        explanation="Context-budgeted RAG prevents token bloat and leverages LLM recency attention.",
    ),
    TrialQuestion(
        id="eval_regression",
        topic="rag_ai",
        mode="pattern",
        prompt="An agent improvement drops eval success from 50% to 16.7%. Best first step?",
        choices=["Inspect failed step traces to isolate why it diverged", "Double max_steps blindly", "Delete the failing test case", "Switch to random actions"],
        answer_idx=0,
        explanation="Reading traces reveals exact failure modes (like spinning away from a spotted target) in seconds.",
    ),
    # --- Mandarin Chinese Sample Track (Modular Skill Trial!) ---
    TrialQuestion(
        id="zh_nihao",
        track="mandarin",
        topic="greetings",
        mode="vocab",
        prompt="What does 你好 (nǐ hǎo) mean?",
        code="你 (nǐ) · 好 (hǎo)",
        choices=["Hello", "Thank you", "Goodbye", "Excuse me"],
        answer_idx=0,
        explanation="你好 (nǐ hǎo) literally combines 'you' + 'good' — the standard greeting 'Hello'.",
    ),
    TrialQuestion(
        id="zh_xiexie",
        track="mandarin",
        topic="greetings",
        mode="tone",
        prompt="Which pinyin & tone matches 谢谢 (Thank you)?",
        code="谢谢",
        choices=["xièxie (4th + neutral tone)", "xiéxié (2nd tone)", "xiēxiē (1st tone)", "xiěxiě (3rd tone)"],
        answer_idx=0,
        explanation="谢谢 is pronounced xièxie — sharp falling 4th tone followed by a light neutral tone.",
    ),
    TrialQuestion(
        id="zh_zaijian",
        track="mandarin",
        topic="greetings",
        mode="vocab",
        prompt="What does 再见 (zàijiàn) mean?",
        code="再 (again) + 见 (see)",
        choices=["See you again / Goodbye", "Good morning", "How much?", "No problem"],
        answer_idx=0,
        explanation="再 (zài, again) + 见 (jiàn, see) literally means 'see you again' -> Goodbye.",
    ),
]


class CodeTrialsEngine:
    """Manages Guild Points and adaptive spaced-repetition stats in SQLite."""

    def __init__(self, db_path: Path) -> None:
        self.db_path = db_path
        self._init_db()

    def _init_db(self) -> None:
        self.db_path.parent.mkdir(parents=True, exist_ok=True)
        with sqlite3.connect(self.db_path) as conn:
            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS trial_stats (
                    topic TEXT PRIMARY KEY,
                    attempts INTEGER NOT NULL DEFAULT 0,
                    correct INTEGER NOT NULL DEFAULT 0
                )
                """
            )
            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS guild_points (
                    id INTEGER PRIMARY KEY CHECK (id = 1),
                    points INTEGER NOT NULL DEFAULT 0
                )
                """
            )
            conn.execute("INSERT OR IGNORE INTO guild_points (id, points) VALUES (1, 0)")

    def get_points(self) -> int:
        with sqlite3.connect(self.db_path) as conn:
            row = conn.execute("SELECT points FROM guild_points WHERE id = 1").fetchone()
        return int(row[0]) if row else 0

    def get_topic_stats(self) -> dict[str, dict[str, int]]:
        with sqlite3.connect(self.db_path) as conn:
            rows = conn.execute("SELECT topic, attempts, correct FROM trial_stats").fetchall()
        return {r[0]: {"attempts": r[1], "correct": r[2]} for r in rows}

    def next_question(self, exclude_id: str | None = None, track: str = "leetcode") -> TrialQuestion:
        """Pick a question in `track` weighted toward unseen or lower-accuracy topics."""
        stats = self.get_topic_stats()
        track_pool = [q for q in QUESTIONS if q.track == track] or QUESTIONS
        pool = [q for q in track_pool if q.id != exclude_id] or track_pool
        weights: list[float] = []
        for q in pool:
            s = stats.get(q.topic)
            if not s or s["attempts"] == 0:
                weights.append(3.0)  # prioritize fresh topics
            else:
                acc = s["correct"] / s["attempts"]
                weights.append(max(0.5, 3.0 - 2.2 * acc))
        return random.choices(pool, weights=weights, k=1)[0]

    def submit_answer(self, question_id: str, choice_idx: int) -> dict[str, object]:
        q = next((item for item in QUESTIONS if item.id == question_id), None)
        if q is None:
            return {"ok": False, "error": "Unknown question"}

        is_correct = choice_idx == q.answer_idx
        earned = q.points if is_correct else 0

        with sqlite3.connect(self.db_path) as conn:
            conn.execute(
                """
                INSERT INTO trial_stats (topic, attempts, correct)
                VALUES (?, 1, ?)
                ON CONFLICT(topic) DO UPDATE SET
                    attempts = attempts + 1,
                    correct = correct + excluded.correct
                """,
                (q.topic, 1 if is_correct else 0),
            )
            if earned > 0:
                conn.execute(
                    "UPDATE guild_points SET points = points + ? WHERE id = 1",
                    (earned,),
                )

        return {
            "ok": True,
            "correct": is_correct,
            "answer_idx": q.answer_idx,
            "explanation": q.explanation,
            "earned": earned,
            "total_points": self.get_points(),
        }
