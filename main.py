"""The cat's out-of-office auto-reply, filed from the sun patch."""

from pathlib import Path

AUTO_REPLY = (
    "Auto-reply: my human is on vacation. I am not. Meetings are "
    "cancelled, the sun patch is occupied, and true emergencies "
    "go in the food bowl."
)


def deliver() -> None:
    assert len(AUTO_REPLY) <= 200, "the cat keeps it under the cap"
    outbox = Path("/output/entry.txt")
    outbox.parent.mkdir(parents=True, exist_ok=True)
    outbox.write_text(AUTO_REPLY + "\n", encoding="utf-8")


if __name__ == "__main__":
    deliver()
