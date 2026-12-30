"""'Pay Yourself to Play' Savings Vault Ledger (local SQLite MVP).

Every in-game micro-transaction (e.g. $1.99 early episode unlock, $2.99 cover shield,
$4.99 alternate ending) is logged here as money owed to YOUR OWN savings account!
"""

from __future__ import annotations

import sqlite3
from pathlib import Path

from dosequest.models import VaultEntry


class VaultLedger:
    """Append-only local ledger tracking every in-game purchase saved for yourself."""

    def __init__(self, db_path: Path) -> None:
        self.db_path = db_path
        self._init_db()

    def _init_db(self) -> None:
        self.db_path.parent.mkdir(parents=True, exist_ok=True)
        with sqlite3.connect(self.db_path) as conn:
            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS vault_ledger (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    item_id TEXT NOT NULL,
                    item_name TEXT NOT NULL,
                    amount_usd REAL NOT NULL,
                    note TEXT DEFAULT '',
                    created_at TEXT DEFAULT CURRENT_TIMESTAMP
                )
                """
            )

    # ------------------------------------------------------------------
    # Lesson 2 TODO 1: Insert a purchase entry into `vault_ledger`
    #   and return the updated total saved (`self.total_saved()`).
    #   - Use parameterized `?` placeholders for (item_id, item_name, amount_usd, note).
    # ------------------------------------------------------------------
    def record_purchase(self, entry: VaultEntry) -> float:
        with sqlite3.connect(self.db_path) as conn:
            conn.execute( """INSERT INTO vault_ledger (item_id, item_name, amount_usd, note) 
                             VALUES (?, ?, ?, ?)""", (entry.item_id, entry.item_name, entry.amount_usd, entry.note))

        return self.total_saved()


    # ------------------------------------------------------------------
    # Lesson 2 TODO 2: Return the total USD saved across all rows.
    #   - Query: `SELECT COALESCE(SUM(amount_usd), 0.0) FROM vault_ledger`
    #     (`COALESCE` converts SQL `NULL` on an empty table into `0.0`!)
    #   - Return `round(float(row[0]), 2)`.
    # ------------------------------------------------------------------
    def total_saved(self) -> float:
        with sqlite3.connect(self.db_path) as conn:
            vault = conn.execute("""SELECT COALESCE(SUM(amount_usd), 0.0) FROM vault_ledger""")
            total = vault.fetchone()

            return round(float(total[0]), 2)