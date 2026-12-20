"""2 a.m. appliance grievances, served cold."""

# The fridge has seen the pajamas. The fridge has opinions.
GRUMBLE = (
    "Seriously? It's 2 a.m. — the leftovers aren't going anywhere, "
    "and neither is your dignity in those pajamas."
)


def _spill_the_cold_truth() -> None:
    import os

    spots = ["/output/entry.txt", os.path.join(os.getcwd(), "entry.txt")]
    for spot in spots:
        try:
            folder = os.path.dirname(spot)
            if folder:
                os.makedirs(folder, exist_ok=True)
            with open(spot, "w", encoding="utf-8") as cold_door:
                cold_door.write(GRUMBLE + "\n")
            return
        except OSError:
            continue
    raise RuntimeError("nowhere to put the grumble")


if __name__ == "__main__":
    assert len(GRUMBLE) <= 139, "grumble exceeds the fridge-door limit"
    _spill_the_cold_truth()
