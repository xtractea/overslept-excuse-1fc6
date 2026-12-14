# A ceasefire, honored in the breach.
from pathlib import Path

parts = {
    "alarm": "My alarm rang",
    "truce": "I negotiated a five-minute ceasefire",
    "result": "somehow woke up in a different tax year",
}
sentence = f"{parts['alarm']}, {parts['truce']}, and {parts['result']}."

def wake(cap: int = 120) -> None:
    if len(sentence) > cap:
        raise ValueError(f"overslept by {len(sentence) - cap} chars")
    Path("/output").mkdir(parents=True, exist_ok=True)
    Path("/output/entry.txt").write_text(sentence + "\n", encoding="utf-8")


if __name__ == "__main__":
    wake()
