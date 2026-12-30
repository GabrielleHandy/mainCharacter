"""Offline unit tests for the Pay-Yourself Savings Vault ledger."""

from __future__ import annotations

from pathlib import Path

from dosequest.models import VaultEntry
from dosequest.vault import VaultLedger


def test_empty_vault_returns_zero(tmp_path: Path) -> None:
    vault = VaultLedger(tmp_path / "vault.db")
    assert vault.total_saved() == 0.0


def test_record_purchase_accumulates_cleanly(tmp_path: Path) -> None:
    vault = VaultLedger(tmp_path / "vault.db")

    total = vault.record_purchase(
        VaultEntry(item_id="ep2_unlock", item_name="Early Ep 2 Unlock", amount_usd=1.99)
    )
    assert total == 1.99

    total = vault.record_purchase(
        VaultEntry(item_id="cover_shield", item_name="Cover Shield", amount_usd=2.99)
    )
    assert total == 4.98
    assert vault.total_saved() == 4.98
