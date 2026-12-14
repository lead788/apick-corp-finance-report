#!/usr/bin/env python3
"""기업 재무 요약 리포트 — 법인등록번호로 매출·영업이익·순이익·자산·부채·자본을 뽑아 부채비율과 영업이익률까지 계산합니다."""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from apick_lib.engine import main  # noqa: E402


def run():
    with open(os.path.join(HERE, "recipe.json"), encoding="utf-8") as fh:
        recipe = json.load(fh)
    return main(recipe, sys.argv[1:])


if __name__ == "__main__":
    sys.exit(run())
