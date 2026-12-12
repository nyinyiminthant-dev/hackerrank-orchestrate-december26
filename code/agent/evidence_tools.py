from __future__ import annotations

import sqlite3
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable


def rows(con: sqlite3.Connection, sql: str, params: Iterable = ()) -> list[dict]:
    con.row_factory = sqlite3.Row
    return [dict(row) for row in con.execute(sql, tuple(params))]


@dataclass
class EvidenceStore:
    dataset_dir: Path

    def _db(self, name: str) -> sqlite3.Connection:
        con = sqlite3.connect(self.dataset_dir / name)
        con.row_factory = sqlite3.Row
        return con

    def brief(self, campaign_id: str) -> str:
        brief_dir = self.dataset_dir / "campaign_briefs"
        for path in brief_dir.glob("*.md"):
            text = path.read_text(encoding="utf-8")
            if f"`{campaign_id}`" in text:
                return text
        return ""

    def scopes(self, case_id: str) -> list[dict]:
        with self._db("case_scopes.sqlite") as con:
            return rows(con, "SELECT * FROM case_scopes WHERE case_id=? ORDER BY scope_id", (case_id,))

    def ads_for_campaign(self, campaign_id: str) -> list[dict]:
        with self._db("ads.sqlite") as con:
            return rows(con, "SELECT * FROM ads WHERE campaign_id=? ORDER BY ad_id", (campaign_id,))

    def deliveries_for_scope(self, scope_id: str, as_of: str) -> list[dict]:
        with self._db("delivery_report.sqlite") as con:
            return rows(con, "SELECT * FROM delivery_report WHERE scope_id=? AND delivery_date<=? ORDER BY ad_id, delivery_id", (scope_id, as_of))

    def delivery(self, delivery_id: str) -> dict | None:
        with self._db("delivery_report.sqlite") as con:
            result = rows(con, "SELECT * FROM delivery_report WHERE delivery_id=?", (delivery_id,))
            return result[0] if result else None

    def outcomes(self, delivery_id: str, as_of: str) -> list[dict]:
        with self._db("outcome_reports.sqlite") as con:
            return rows(con, "SELECT * FROM outcome_reports WHERE delivery_id=? AND (reported_on<=? OR reported_on IS NULL) ORDER BY report_id", (delivery_id, as_of))

    def secondary(self, delivery_id: str, as_of: str) -> list[dict]:
        with self._db("secondary_reports.sqlite") as con:
            return rows(con, "SELECT * FROM secondary_reports WHERE delivery_id=? AND (reported_on<=? OR reported_on IS NULL) ORDER BY report_id", (delivery_id, as_of))

    def secondary_for_candidate(
        self,
        delivery_id: str,
        ad_id: str,
        scope_id: str,
        as_of: str,
    ) -> list[dict]:
        with self._db("delivery_report.sqlite") as con:
            delivery = rows(
                con,
                """SELECT delivery_id, scope_id, ad_id
                   FROM delivery_report
                   WHERE delivery_id=? AND scope_id=? AND ad_id=?""",
                (delivery_id, scope_id, ad_id),
            )
        if not delivery:
            return []
        return self.secondary(delivery_id, as_of)

    def ad_limits(self, scope_id: str, ad_id: str, as_of: str) -> list[dict]:
        with self._db("ad_limits.sqlite") as con:
            return rows(con, "SELECT * FROM ad_limits WHERE scope_id=? AND ad_id=? AND effective_on<=? AND reported_on<=? ORDER BY effective_on DESC, limit_id DESC", (scope_id, ad_id, as_of, as_of))

    def comparisons_for_deliveries(self, delivery_ids: list[str], as_of: str | None = None) -> list[dict]:
        if not delivery_ids:
            return []
        placeholders = ",".join("?" for _ in delivery_ids)
        with self._db("ab_tests.sqlite") as con:
            sql = f"SELECT * FROM ab_tests WHERE delivery_id IN ({placeholders})"
            params = list(delivery_ids)
            if as_of:
                sql += " AND (reported_on IS NULL OR reported_on<=?)"
                params.append(as_of)
            sql += " ORDER BY comparison_id, arm_id"
            return rows(con, sql, params)

    def video_segments(self, delivery_id: str, as_of: str) -> list[dict]:
        with self._db("video_segment_metrics.sqlite") as con:
            return rows(con, "SELECT * FROM video_segment_metrics WHERE delivery_id=? AND reported_on<=? ORDER BY segment_start_ms", (delivery_id, as_of))
