#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""坤元资生引擎测试：注册契约 / 化生留痕 / 谱系回溯 / 封印篡改现形 / 安全模式。"""

import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from kunyuan_genesis import (CyclicBirthError, DuplicateSeedError,
                             KunYuanGenesis, TamperError, UnbornError)


class TestSeedContract(unittest.TestCase):
    """注册契约：元种是唯一无源起点。"""

    def test_seed_registered(self):
        ky = KunYuanGenesis()
        h = ky.register_seed("元种甲", {"v": 1})
        self.assertEqual(len(h), 16)
        self.assertIn("元种甲", ky._seeds)

    def test_seed_duplicate_rejected(self):
        ky = KunYuanGenesis()
        ky.register_seed("元种甲", {"v": 1})
        with self.assertRaises(DuplicateSeedError):
            ky.register_seed("元种甲", {"v": 2})

    def test_seed_name_collides_with_thing(self):
        ky = KunYuanGenesis()
        ky.register_seed("Ω₀", 0)
        ky.derive("一物", ["Ω₀"], "rule")
        with self.assertRaises(DuplicateSeedError):
            ky.register_seed("一物", 1)

    def test_seed_recorded_in_births(self):
        ky = KunYuanGenesis()
        ky.register_seed("元种甲", 1)
        kinds = [b["kind"] for b in ky.births()]
        self.assertEqual(kinds, ["seed"])


class TestDeriveAndLineage(unittest.TestCase):
    """化生留痕与谱系回溯。"""

    def setUp(self):
        self.ky = KunYuanGenesis()
        self.ky.register_seed("Ω₀", {"origin": True})

    def test_derive_from_seed(self):
        h = self.ky.derive("两仪", ["Ω₀"], "一生二")
        self.assertEqual(len(h), 16)
        self.assertIn("两仪", self.ky._things)

    def test_derive_from_unborn_rejected(self):
        with self.assertRaises(UnbornError):
            self.derive_guard()

    def derive_guard(self):
        self.ky.derive("妄物", ["无源"], "无据")

    def test_derive_without_parents_rejected(self):
        with self.assertRaises(UnbornError):
            self.ky.derive("无母物", [], "无母")

    def test_derive_duplicate_name_rejected(self):
        self.ky.derive("一物", ["Ω₀"], "r1")
        with self.assertRaises(DuplicateSeedError):
            self.ky.derive("一物", ["Ω₀"], "r2")

    def test_self_parent_rejected(self):
        with self.assertRaises(CyclicBirthError):
            self.ky.derive("自生物", ["自生物"], "自生")

    def test_lineage_terminates_at_seed(self):
        self.ky.derive("两仪", ["Ω₀"], "一生二")
        self.ky.derive("四象", ["两仪"], "二生四")
        lin = self.ky.lineage("四象")
        self.assertEqual(lin[-1], "Ω₀")
        self.assertIn("四象", lin)

    def test_lineage_of_seed_is_self(self):
        self.assertEqual(self.ky.lineage("Ω₀"), ["Ω₀"])

    def test_lineage_of_unknown_rejected(self):
        with self.assertRaises(UnbornError):
            self.ky.lineage("无名")

    def test_births_append_only(self):
        self.ky.derive("两仪", ["Ω₀"], "一生二")
        before = len(self.ky.births())
        self.ky.derive("四象", ["两仪"], "二生四")
        after = self.ky.births()
        self.assertEqual(len(after), before + 1)
        self.assertEqual([b["name"] for b in after], ["Ω₀", "两仪", "四象"])


class TestSealAndSafeMode(unittest.TestCase):
    """封印篡改现形与只读安全模式。"""

    def setUp(self):
        self.ky = KunYuanGenesis()
        self.ky.register_seed("Ω₀", {"origin": True})
        self.ky.derive("两仪", ["Ω₀"], "一生二")

    def test_verify_before_seal_rejected(self):
        with self.assertRaises(TamperError):
            self.ky.verify()

    def test_seal_then_verify_ok(self):
        self.ky.seal()
        result = self.ky.verify()
        self.assertTrue(result["ok"])
        self.assertEqual(result["seeds"], 1)
        self.assertEqual(result["things"], 1)

    def test_tamper_detected(self):
        self.ky.seal()
        self.ky._things["两仪"]["rule"] = "私改规则"
        self.assertFalse(self.ky.verify()["ok"])

    def test_post_seal_derive_blocked(self):
        self.ky.seal()
        with self.assertRaises(TamperError):
            self.ky.derive("封后物", ["Ω₀"], "封后化生")

    def test_post_seal_seed_blocked(self):
        self.ky.seal()
        with self.assertRaises(TamperError):
            self.ky.register_seed("封后种", 1)

    def test_safe_mode_requires_seal(self):
        with self.assertRaises(TamperError):
            self.ky.safe_mode(True)

    def test_safe_mode_readonly(self):
        self.ky.seal()
        self.assertTrue(self.ky.safe_mode(True))
        self.assertTrue(self.ky.is_safe())
        with self.assertRaises(TamperError):
            self.ky.derive("安全模式物", ["Ω₀"], "禁生")

    def test_ledger_roundtrip(self):
        with tempfile.TemporaryDirectory() as td:
            path = os.path.join(td, "ledger.json")
            ky1 = KunYuanGenesis(path)
            ky1.register_seed("Ω₀", 0)
            ky1.seal()
            ky2 = KunYuanGenesis(path)
            self.assertIn("Ω₀", ky2._seeds)
            self.assertIsNotNone(ky2._seal)


if __name__ == "__main__":
    unittest.main()
