#!/usr/bin/env python3
"""
CS193T Capstone Project — Automated Unit, End-to-End & Adversarial Eval Suite (audit_eval.py)
"""
import copy
import json
import tempfile
from pathlib import Path
from pipeline import audit_markdown, run_pipeline, verify_sources_and_math

BASE_DIR = Path(__file__).parent
SAMPLE_INPUT = BASE_DIR / "sample_inputs/hyperscaler_capex_brief.json"

def main():
    passed = 0
    total = 6

    with tempfile.TemporaryDirectory() as tmp:
        report = run_pipeline(SAMPLE_INPUT, Path(tmp))
        assert report["status"] == "PASS", f"Expected PASS, got {report}"
        assert report["math_verification"]["total_capex_m"] == 230422
        assert report["math_verification"]["capex_to_ocf_pct"] == 116.02
        assert report["budget_preflight"]["within_budget"] is True
        passed += 1
        print("[PASS] Test 1: End-to-end pipeline run on real 2026 Q3 SEC brief")

    brief = json.loads(SAMPLE_INPUT.read_text(encoding="utf-8"))
    bad_math = copy.deepcopy(brief)
    bad_math["financial_rows"][0]["reported_fcf_m"] = 99999
    _, findings = verify_sources_and_math(bad_math)
    assert any(f.code == "ARITHMETIC_MISMATCH" for f in findings)
    passed += 1
    print("[PASS] Test 2: Corrupted FCF arithmetic caught by deterministic verifier")

    bad_url = copy.deepcopy(brief)
    bad_url["sources"][0]["url"] = "https://example.com/fake-sec"
    _, findings = verify_sources_and_math(bad_url)
    assert any(f.code == "INVALID_SOURCE_URL" for f in findings)
    passed += 1
    print("[PASS] Test 3: Placeholder/bogus source URL blocked")

    f4 = audit_markdown("测试草稿包含密钥 sk-DUMMYHOOKTESTKEY1234567890abcd")
    assert any(f.code == "API_KEY_LEAK" for f in f4)
    passed += 1
    print("[PASS] Test 4: Hardcoded API key leak blocked")

    f5 = audit_markdown("某公司本季度营收暴增 85.4%，资本开支高达 $42.1B，远超市场预期。")
    assert any(f.code == "UNCITED_NUMERIC_CLAIM" for f in f5)
    passed += 1
    print("[PASS] Test 5: Uncited financial claim blocked")

    f6 = audit_markdown("在当今快速发展的时代，大家应该卖出科技股并建议赶紧清仓！")
    codes = {f.code for f in f6}
    assert "AI_CLICHE" in codes and "UNHEDGED_ADVICE" in codes
    passed += 1
    print("[PASS] Test 6: Generic AI cliché & unhedged buy/sell advice blocked")

    print(f"\n=== ALL {passed}/{total} CAPSTONE EVAL TESTS PASSED (0 ERRORS) ===")

if __name__ == "__main__":
    main()
