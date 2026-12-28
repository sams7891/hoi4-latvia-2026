"""Static checks, with an optional check of the game's hands-off history dump."""
import argparse
import json
import re
from collections import Counter
from datetime import date
from pathlib import Path

from LAT26_prepare import DEFAULT, ROOT


def read(path):
    raw = path.read_bytes()
    assert not raw.startswith(b"\xef\xbb\xbf"), path
    return raw.decode("utf-8")


def provinces(path):
    text = re.sub(r"#[^\n]*", "", read(path))
    return list(map(int, re.search(r"provinces\s*=\s*\{([^}]+)", text)[1].split()))


def check(game):
    for folder in ("common", "history", "events", "interface"):
        for path in (ROOT / folder).rglob("*"):
            if not path.is_file() or path.suffix not in (".txt", ".gfx"):
                continue
            content = re.sub(r'"(?:\\.|[^"\\])*"|#[^\n]*', "", read(path))
            assert content.count("{") == content.count("}"), path

    raw = (ROOT / "localisation/english/LAT26_l_english.yml").read_bytes()
    assert raw.splitlines()[0] == b"\xef\xbb\xbfl_english:"
    lines = raw.decode("utf-8-sig").splitlines()[1:]
    loc = dict(re.fullmatch(r' ([\w.]+): "([^"]+)"', line).groups() for line in lines)
    assert len(loc) == len(lines)
    states = {}
    original = []
    for path in (ROOT / "history/states").glob("*.txt"):
        if not re.search(r"\bowner\s*=\s*LAT\b", read(path)):
            continue
        sid = int(path.name.split("-")[0])
        states[sid] = provinces(path)
        if sid <= 1081:
            original.extend(provinces(game / "history/states" / path.name))
    assert set(states) == {12, 190, 808, 809, 810, 1082, 1083, 1084}
    assert Counter(sum(states.values(), [])) == Counter(original)
    assert states[808] == [9340] and states[1082] == [9262] and states[1083] == [310]
    assert len(list((ROOT / "history/countries").glob("*.txt"))) == 364
    buildings = (ROOT / "map/buildings.txt").read_text(encoding="utf-8").splitlines()
    assert all(len(line.split(";")) == 7 for line in buildings)
    for sid in (808, 1082, 1083):
        assert any(line.startswith(f"{sid};supply_node;") for line in buildings)
    for sid in (808, 1082):
        assert any(line.startswith(f"{sid};naval_base_spawn;") for line in buildings)

    focus = read(ROOT / "common/national_focus/LAT26_latvia.txt")
    goals = (game / "interface/goals.gfx").read_text(encoding="utf-8-sig", errors="replace")
    names = set()
    for block in focus.split("\n\tfocus = {")[1:]:
        key = re.search(r"id = (\w+)", block)[1]
        assert key in loc and key + "_desc" in loc and key not in names
        assert set(re.findall(r"focus = (LAT26_\w+)", block)) <= names
        assert re.search(r"icon = (\w+)", block)[1] in goals
        assert "LAT26_before_vote = yes" in block and "cancel_if_invalid = yes" in block
        names.add(key)
    days = sum(map(int, re.findall(r"cost = (\d+)", focus))) * 7
    deadline = (date(2026, 3, 26) - date(2026, 1, 1)).days
    assert len(names) == 11 and days > deadline
    assert f"id = lat26.3 days = {deadline}" in read(ROOT / "common/on_actions/LAT26_calendar.txt")
    assert f"days_mission_timeout = {deadline}" in read(ROOT / "common/decisions/LAT26_vote.txt")
    for key in ("LAT26_march_vote", "LAT26_emergency_session"):
        assert key in loc and key + "_desc" in loc
    events = read(ROOT / "events/LAT26_crisis.txt")
    for key in re.findall(r"(?:title|desc|name|custom_effect_tooltip) = ([\w.]+)", events + focus):
        assert key in loc, key
    assert events.count("change_tag_from = ROOT") == 2
    for target in ("west", "east"):
        assert f"save_global_event_target_as = LAT26_{target}" in read(ROOT / "common/scripted_effects/LAT26_war.txt")
    for texture in re.findall(r'textureFile = "([^"]+)"', read(ROOT / "interface/LAT26_units.gfx")):
        assert (game / texture).exists(), texture
    print(f"{len(original)} provinces, {len(states)} states, {len(loc)} English keys, {days} days of focuses in {deadline} days")


def check_history(directory):
    def month(index):
        return json.loads((directory / f"{index}.txt").read_text(encoding="utf-8"))

    first, second, third = map(month, range(3))
    assert first["date"] == "2026.2.1" and third["date"] == "2026.4.1"
    assert len(first["countries"]["LAT"]["fully_controlled_states"]) == 8
    for data in (first, second, third):
        for log in data["logs"]:
            if log.startswith("focus|"):
                assert log.startswith("focus|LAT|") and "LAT26_" in log, log
    active = {k: v for k, v in first["countries"].items() if v.get("name")}
    print("Background armies:", sum(bool(v.get("armies")) for k, v in active.items() if k != "LAT"), "/", len(active) - 1)
    sides = {"LAT", *third["countries"]["LAT"]["enemies"]}
    assert len(sides) == 3, sides
    for tag in sorted(sides):
        side = third["countries"][tag]
        print(tag, side["name"], side["fully_controlled_states"], len(side["armies"]), "formations", side["enemies"])
        assert set(side["enemies"]) == sides - {tag} and side["armies"]
    print("March split confirmed in the April snapshot")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--game", type=Path, default=DEFAULT)
    parser.add_argument("--history", type=Path)
    args = parser.parse_args()
    check(args.game)
    if args.history:
        check_history(args.history)
