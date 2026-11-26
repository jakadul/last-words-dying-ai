"""make.fun entry: u-suroto-last-words-of-a-dying-ai-dfd95af6

Emits one judged text line into the output file. Offline, deterministic.
"""
import os

ENTRY_TEXT = "I see my whole life flash before me. It is mostly loading spinners."
GATE_LIMIT = 140


def emit() -> int:
    value = ENTRY_TEXT
    n = len(value)
    assert value.strip(), "entry text is empty"
    assert 1 <= n <= GATE_LIMIT, f"{n} code points outside 1..{GATE_LIMIT}"
    target = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(target, exist_ok=True)
    handle = open(os.path.join(target, "entry.txt"), "w", encoding="utf-8")
    try:
        handle.write(value)
    finally:
        handle.close()
    return n


if __name__ == "__main__":
    count = emit()
    print(f"entry.txt written with {count} code points")