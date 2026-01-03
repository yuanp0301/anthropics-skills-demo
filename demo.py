"""Command-line demo showcasing a tiny anthropics.skills workflow in Python."""
from __future__ import annotations

import argparse
import json
from typing import Any, Dict

from anthropics.skills import SkillRegistry


registry = SkillRegistry()


@registry.register("greet", "Greet a user by name in Chinese.")
def greet(name: str) -> str:
    return f"你好，{name}! 很高兴认识你。"


@registry.register("estimate_shipping", "Estimate a shipping cost based on weight and distance.")
def estimate_shipping(weight_kg: float, distance_km: float) -> str:
    base_fee = 8.0
    variable_fee = 0.25 * weight_kg + 0.03 * distance_km
    total = round(base_fee + variable_fee, 2)
    return f"Estimated cost: ¥{total} (weight={weight_kg}kg, distance={distance_km}km)"


@registry.register("summarize", "Summarize a block of text with a word limit.")
def summarize(text: str, max_words: int = 20) -> str:
    words = text.split()
    trimmed = words[:max_words]
    suffix = "…" if len(words) > max_words else ""
    return " ".join(trimmed) + suffix


def parse_kwargs(raw: str) -> Dict[str, Any]:
    try:
        data = json.loads(raw)
    except json.JSONDecodeError as exc:  # pragma: no cover - user input guard
        raise SystemExit(f"无法解析JSON参数: {exc}") from exc
    if not isinstance(data, dict):  # pragma: no cover - user input guard
        raise SystemExit("参数必须是一个JSON对象，例如: '{\\\"name\\\": \\\"小明\\\"}'")
    return data


def main() -> None:
    parser = argparse.ArgumentParser(description="anthropics.skills demo")
    subparsers = parser.add_subparsers(dest="command", required=True)

    subparsers.add_parser("list", help="列出所有可用技能")

    call_parser = subparsers.add_parser("call", help="调用特定技能")
    call_parser.add_argument("name", help="技能名称")
    call_parser.add_argument("payload", help="调用参数，JSON格式")

    args = parser.parse_args()

    if args.command == "list":
        print("可用技能:")
        for line in registry.describe():
            print(line)
    elif args.command == "call":
        kwargs = parse_kwargs(args.payload)
        result = registry.invoke(args.name, **kwargs)
        print(json.dumps({"skill": args.name, "result": result}, ensure_ascii=False))


if __name__ == "__main__":
    main()
