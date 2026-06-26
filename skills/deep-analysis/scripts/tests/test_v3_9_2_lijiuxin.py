"""Regression for v3.9.2 · 李久鑫 / 手万哥 · A 股题材龙头波段评委."""
from __future__ import annotations

import sys
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(SCRIPTS))


def _mainline_leader_stock():
    return {
        "market": "A",
        "ticker": "300308.SZ",
        "name": "中际旭创",
        "industry": "通信 / 光模块 / 算力链",
        "market_cap_yi": 420,
        "has_positive_catalyst": True,
        "sentiment_heat": 82,
        "stage_num": 2,
        "industry_rank": 1,
        "lhb_30d_count": 1,
        "pct_from_year_high": -12,
        "vol_amplified": True,
    }


def test_lijiuxin_registered_as_f_group_youzi():
    from lib.investor_db import INVESTORS, by_id

    inv = by_id("li_jiuxin")
    assert inv is not None, "investor_db 缺 li_jiuxin"
    assert inv["name"] == "李久鑫"
    assert inv["alias"] == "手万哥"
    assert inv["group"] == "F"
    assert len(INVESTORS) == 67


def test_lijiuxin_rules_scope_persona_profile_avatar():
    from lib.investor_criteria import INVESTOR_RULES
    from lib.investor_knowledge import MARKET_SCOPE
    from lib.investor_personas import PERSONAS
    from lib.investor_profile import get_profile

    assert len(INVESTOR_RULES.get("li_jiuxin", [])) >= 6
    assert MARKET_SCOPE.get("li_jiuxin") == "A"
    assert PERSONAS["li_jiuxin"]["bullish"][0].startswith("沙雕，我买的票一手都几万，你买不起")
    assert PERSONAS["li_jiuxin"]["bearish"][0].startswith("沙雕，我买的票一手都几万，你买不起")
    assert PERSONAS["li_jiuxin"]["neutral"][0].startswith("沙雕，我买的票一手都几万，你买不起")
    profile = get_profile("li_jiuxin", "F")
    assert "题材龙头" in profile["time_horizon"]
    assert "杠杆" in profile["position_sizing"]
    assert (SCRIPTS.parent / "assets" / "avatars" / "li_jiuxin.svg").is_file()


def test_lijiuxin_bullish_on_a_share_mainline_leader():
    from lib.investor_evaluator import evaluate

    result = evaluate("li_jiuxin", _mainline_leader_stock())
    assert result["signal"] == "bullish"
    assert result["score"] >= 80


def test_lijiuxin_bearish_without_mainline_or_trend():
    from lib.investor_evaluator import evaluate

    result = evaluate("li_jiuxin", {
        "market": "A",
        "ticker": "600519.SH",
        "name": "贵州茅台",
        "industry": "白酒",
        "market_cap_yi": 23000,
        "has_positive_catalyst": False,
        "sentiment_heat": 32,
        "stage_num": 1,
        "industry_rank": 8,
        "lhb_30d_count": 0,
    })
    assert result["signal"] == "bearish"


def test_lijiuxin_skips_non_a_share_market():
    from lib.investor_evaluator import evaluate

    result = evaluate("li_jiuxin", {"market": "US", "ticker": "NVDA", "name": "NVIDIA"})
    assert result["signal"] == "skip"
