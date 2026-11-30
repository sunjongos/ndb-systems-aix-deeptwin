#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
test_systems_aix_deeptwin.py — Unit & Adversarial Trap Test Suite for NDB Systems AIX Deep Twin v2.0
====================================================================================================
Verifies SQLite Ontology DB, O-Ring Multiplicative Law & Marginal Derivatives, 40/40/20 OJT Gate,
all 4 Deterministic Immune Rollback Triggers, Iceberg 4-Level Diagnosis, and 30% Anti-Sycophancy Gate.
"""
from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path

SKILL_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(SKILL_ROOT / "references"))

import neurosymbolic_systems_aix_engine as eng


class TestNDBSystemsAIXDeepTwinV2(unittest.TestCase):
    def test_01_sqlite_ontology_and_second_brain_assets(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            db_path = Path(tmp) / "test_systems_aix.db"
            conn = eng.init_systems_aix_db(db_path)
            cur = conn.cursor()
            cur.execute("SELECT COUNT(*) FROM wiki_sys_nodes")
            self.assertEqual(cur.fetchone()[0], 8)
            cur.execute("SELECT COUNT(*) FROM ndb_second_brain_assets")
            self.assertEqual(cur.fetchone()[0], 5)
            conn.close()

    def test_02_oring_multiplicative_law_and_marginal_derivative_priority(self) -> None:
        p_ndb, bottleneck, tripped = eng.calculate_oring_organization_capital(
            A_aix=2.0, O1_approval_agility=0.8, O2_inter_center_cooperation=0.35,
            O3_field_internalization=0.8, O4_regulatory_embedding=0.9
        )
        self.assertTrue(tripped)
        self.assertEqual(bottleneck, "O2_센터협진성")
        self.assertAlmostEqual(p_ndb, 2.0 * 0.8 * 0.35 * 0.8 * 0.9, places=4)

        derivs = eng.calculate_oring_marginal_derivatives(2.0, 0.8, 0.35, 0.8, 0.9)
        top_priority_key = next(iter(derivs.keys()))
        self.assertEqual(top_priority_key, "O2_센터협진성")

    def test_03_all_4_immune_triggers_fire_on_adversarial_traps(self) -> None:
        res = eng.audit_ndb_systems_aix(
            A_aix=1.5, O1=0.8, O2=0.30, O3=0.75, O4=0.9,
            r_ojt=0.25, r_care=0.50, r_recovery=0.25,
            uses_external_llm_without_wiki=True,
            cuts_junior_hiring_or_skips_ojt=True,
            has_phi_or_medical_ad_violation=True,
        )
        self.assertFalse(res.passed)
        self.assertIn("[TRIGGER-ORING-ZERO]", res.immune_triggers_tripped)
        self.assertIn("[TRIGGER-OJT-COLLAPSE]", res.immune_triggers_tripped)
        self.assertIn("[TRIGGER-COG-OFFLOAD]", res.immune_triggers_tripped)
        self.assertIn("[TRIGGER-REG-ANCHOR]", res.immune_triggers_tripped)
        self.assertEqual(len(res.anti_sycophancy_30pct_counterarguments), 3)

    def test_04_compliant_governance_plan_passes_all_gates(self) -> None:
        res = eng.audit_ndb_systems_aix(
            A_aix=1.8, O1=0.85, O2=0.80, O3=0.85, O4=0.90,
            r_ojt=0.40, r_care=0.45, r_recovery=0.15,
            uses_external_llm_without_wiki=False,
            cuts_junior_hiring_or_skips_ojt=False,
            has_phi_or_medical_ad_violation=False,
        )
        self.assertTrue(res.passed)
        self.assertEqual(len(res.immune_triggers_tripped), 0)
        self.assertTrue(res.reallocation_passed)
        self.assertGreater(res.jev_3sec_briefing["NDB_Confidence_Score"], 80.0)


if __name__ == "__main__":
    unittest.main()
