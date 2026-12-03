#!/usr/bin/env python3
"""Seriously Upgraded Fried Rice: Wok-Hei Flash.

Writes one complete fried rice recipe to /output/entry.txt:
exact sauce amounts, protein, vegetables, egg and aromatics;
steps with times and heat levels; two variations; three tips for
grains that stay separate, smoky and never soggy. Python 3.13,
standard library only. No network.
"""
import os

TITLE = "CƠM CHIÊN WOK-HEI FLASH"
BASE = "1 bát cơm nguội qua đêm, 200g."

SECTIONS = [
    "SỐT: 15ml xì dầu nhạt, 5ml đậm, 10ml dầu hào, 5ml dầu mè, "
    "1g đường, 2g tiêu trắng.",
    "PROTEIN: 100g tôm ướp 5ml rượu Thiệu Hưng, 2g muối, 10 phút.",
    "RAU: 50g đậu Hà Lan, 50g cà rốt hạt lựu, 40g hành lá.",
    "TRỨNG: 2 quả + 2g muối, đánh tan.",
    "THƠM: 15g tỏi, 10g gừng, 1 ớt sừng.",
]

STEPS = [
    "1. Chảo gang lửa lớn nhất 2 phút (220°C), 15ml dầu, "
    "tôm 60 giây, vớt ra.",
    "2. TRỨNG RIBBON 20 GIÂY: trứng vào dầu nóng, khuấy 20 giây, vớt ra.",
    "3. Tỏi, gừng, ớt phi 30 giây.",
    "4. Cơm + rau vào, đảo 2 phút.",
    "5. Rưới sốt quanh thành chảo, đảo 90 giây.",
    "6. WOK-HEI FLASH 90 GIÂY: lửa lớn nhất, ép cơm 90 giây không đảo "
    "— hạt cháy xém, thơm khói.",
    "7. Tôm, trứng, hành lá vào, đảo 30 giây, tắt bếp.",
]

VARIATIONS = (
    "BIẾN TẤU: (1) Kim chi: 60g kim chi + 10ml nước kim chi, "
    "30g phô mai. (2) Dứa: 80g dứa + 30g hạt điều, "
    "thịt xông khói thay tôm."
)

TIPS = (
    "MẸO: 1) Cơm nguội qua đêm mới rời hạt. "
    "2) Chảo nóng già mới cho dầu, cơm không dính. "
    "3) Sốt rưới thành chảo nóng, caramel hoá 30 giây, đừng đổ lên cơm."
)

MAX_CHARS = 1000


def build_entry() -> str:
    """Assemble the recipe: title, sections, steps, variations, tips."""
    parts = ["{} — {}".format(TITLE, BASE), ""]
    parts.extend(SECTIONS)
    parts.append("")
    parts.extend(STEPS)
    parts.append("")
    parts.append(VARIATIONS)
    parts.append("")
    parts.append(TIPS)
    return "\n".join(parts)


def validate(entry: str) -> None:
    """Raise if the recipe breaks a contest rule or loses a part."""
    if not 1 <= len(entry) <= MAX_CHARS:
        raise ValueError(
            "entry is {} chars, outside 1-{} range".format(
                len(entry), MAX_CHARS))
    for marker in ("SỐT:", "PROTEIN:", "RAU:", "TRỨNG:", "THƠM:",
                   "BIẾN TẤU:", "MẸO:"):
        if marker not in entry:
            raise ValueError("missing section: {}".format(marker))
    for step in STEPS:
        if step not in entry:
            raise ValueError("missing step: {!r}".format(step))
    if "WOK-HEI FLASH 90 GIÂY" not in entry:
        raise ValueError("missing wok-hei flash step")


def main() -> None:
    entry = build_entry()
    validate(entry)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(entry)
    print("wrote /output/entry.txt ({} chars)".format(len(entry)))


if __name__ == "__main__":
    main()
