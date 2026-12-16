"""Практична робота PP-P03. Варіант 06: Витрати за категоріями.

Реалізуйте п'ять функцій за карткою варіанта. Введення й виведення — лише в блоці __main__.
"""

from __future__ import annotations

import re

_NUMBER_RE = re.compile(r"^[+-]?(?:\d+(?:\.\d+)?)$")


def _parse_amount(raw_amount: str) -> float | None:
    """Перевіряє, чи рядок є коректним десятковим числом (без '1.2.3', '.5', '5.')."""
    s = raw_amount.strip().replace(",", ".")
    if not _NUMBER_RE.match(s):
        return None
    val = float(s)
    if val <= 0:
        return None
    return val


def parse_items(text: str) -> list:
    """Розбирає вхідний рядок і нормалізує елементи за правилами картки."""
    if not text or not text.strip():
        return []

    items: list[tuple[str, float]] = []
    for chunk in text.split(";"):
        part = chunk.strip()
        if not part or ":" not in part:
            continue
        raw_cat, raw_val = part.split(":", 1)
        category = raw_cat.strip()
        if not category:
            continue
        amount = _parse_amount(raw_val)
        if amount is None:
            continue
        items.append((category, amount))

    return items


def build_index(items: list) -> dict:
    """Будує словник-індекс за правилом картки."""
    index: dict[str, float] = {}
    for category, amount in items:
        index[category] = index.get(category, 0.0) + float(amount)
    return index


def rank(index: dict, n: int) -> list:
    """Повертає n найкращих пар (ключ, значення) як список кортежів."""
    if n <= 0:
        return []
    ordered = sorted(
        index.items(),
        key=lambda kv: (-kv[1], kv[0]),
    )
    return ordered[:n]


def unique_sorted(items: list) -> list:
    """Повертає унікальні елементи, відсортовані за правилом картки."""
    unique_cats = {item[0] if isinstance(item, (tuple, list)) else item for item in items}
    return sorted(unique_cats)


def solve(text: str, n: str) -> str:
    """Збирає звіт за шаблоном картки."""
    try:
        top_n = int(str(n).strip())
    except ValueError:
        top_n = 0

    items = parse_items(text)
    index = build_index(items)
    top_items = rank(index, top_n)

    lines = [
        f"Витрат: {len(items)}",
        f"Унікальних категорій: {len(index)}",
        f"Найбільші витрати (топ-{top_n}):",
    ]
    for idx, (category, total) in enumerate(top_items, start=1):
        lines.append(f"{idx}. {category}: {total:.2f}")

    return "\n".join(lines)


if __name__ == "__main__":
    print(solve(input("Введіть текст: "), input("Введіть n: ")))
