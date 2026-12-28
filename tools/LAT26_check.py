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
            if not path.is_file() or path.suffix not in (".txt", ".gfx", ".gui"):
                continue
            content = re.sub(r'"(?:\\.|[^"\\])*"|#[^\n]*', "", read(path))
            assert content.count("{") == content.count("}"), path

    lines = []
    for path in (ROOT / "localisation/english").glob("LAT26*_l_english.yml"):
        raw = path.read_bytes()
        assert raw.splitlines()[0] == b"\xef\xbb\xbfl_english:"
        lines.extend(raw.decode("utf-8-sig").splitlines()[1:])
    loc = dict(re.fullmatch(r' ([\w.]+): "([^"]*)"', line).groups() for line in lines)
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

    opening = read(ROOT / "common/national_focus/LAT26_latvia.txt")
    wartime = read(ROOT / "common/national_focus/LAT26_wartime.txt")
    days = check_focuses(game, loc, opening, wartime)
    deadline = (date(2026, 3, 26) - date(2026, 1, 1)).days
    assert days == 175 and days > deadline
    assert f"id = lat26.3 days = {deadline}" in read(ROOT / "common/on_actions/LAT26_calendar.txt")
    assert f"days_mission_timeout = {deadline}" in read(ROOT / "common/decisions/LAT26_vote.txt")
    for key in ("LAT26_march_vote", "LAT26_emergency_session"):
        assert key in loc and key + "_desc" in loc
    events = read(ROOT / "events/LAT26_crisis.txt")
    for key in re.findall(r"(?:title|desc|name|custom_effect_tooltip) = ([\w.]+)", events + opening + wartime):
        assert key in loc, key
    assert events.count("change_tag_from = ROOT") == 2
    for target in ("west", "east"):
        assert f"save_global_event_target_as = LAT26_{target}" in read(ROOT / "common/scripted_effects/LAT26_war.txt")
    for texture in re.findall(r'textureFile = "([^"]+)"', read(ROOT / "interface/LAT26_units.gfx")):
        assert (game / texture).exists(), texture
    check_finance(game, loc)
    print(f"{len(original)} provinces, {len(states)} states, {len(loc)} English keys, {days} days for the compact in {deadline} days")


def check_focuses(game, loc, opening, wartime):
    goals = (game / "interface/goals.gfx").read_text(encoding="utf-8-sig", errors="replace")
    ideas = read(ROOT / "common/ideas/LAT26_emergency.txt")
    sprites = (game / "interface/ideas.gfx").read_text(encoding="utf-8-sig", errors="replace")

    def check_sprite(source, name):
        texture = re.search(rf'name\s*=\s*"{name}"[^}}]*?texturefile\s*=\s*"([^"]+)"', source, re.I)
        assert texture and (game / texture[1]).exists(), name

    for picture in re.findall(r"picture = (\w+)", ideas):
        check_sprite(sprites, f"GFX_idea_{picture}")
    costs, parents, exclusions = {}, {}, {}
    for source, gate in ((opening, "LAT26_before_vote"), (wartime, "LAT26_internal_war")):
        for match in re.finditer(r"^(\t?)(?:shared_)?focus = \{(.*?)^\1\}", source, re.M | re.S):
            block = match[2]
            key = re.search(r"id = (\w+)", block)[1]
            assert key not in costs and key in loc and key + "_desc" in loc, key
            costs[key] = int(re.search(r"cost = (\d+)", block)[1]) * 7
            parents[key] = set(re.findall(r"prerequisite = \{ focus = (\w+)", block))
            exclusions[key] = set(re.findall(r"mutually_exclusive = \{ focus = (\w+)", block))
            check_sprite(goals, re.search(r"icon = (\w+)", block)[1])
            assert f"{gate} = yes" in block and "cancel_if_invalid = yes" in block
            assert re.findall(r"LAT26_pay_(\d+)", block) == re.findall(r"LAT26_afford_(\d+)", block)
            for spirit in re.findall(r"\bidea = (LAT26_\w+)", block):
                assert spirit in loc and spirit + "_desc" in loc and f"{spirit} = {{" in ideas
            if source == wartime:
                assert costs[key] == 7
    assert len(costs) == 28 and list(costs.values()).count(7) == 17
    for key in costs:
        assert parents[key] <= costs.keys()
        assert all(key in exclusions[other] for other in exclusions[key])
    split = read(ROOT / "common/scripted_effects/LAT26_war.txt")
    for city, state, target in (("riga", 808, ""), ("liepaja", 1082, "west"), ("daugavpils", 1083, "east")):
        tree = f"LAT26_{city}_war"
        scope = f"event_target:LAT26_{target} = {{ " if target else ""
        assert f"\n\t{scope}load_focus_tree = {tree}" in split
        body = wartime.split(f"id = {tree}")[1].split("\n}")[0]
        assert body.count(f"controls_state = {state}\n") == 2
        assert set(re.findall(r"shared_focus = (\w+)", body)) == {"LAT26_broadcast", "LAT26_muster"}
    # Optional emergency orders and mutually exclusive paths do not extend the compact.
    required = {"LAT26_compact"}
    while extra := set().union(*(parents[k] for k in required)) - required:
        required.update(extra)
    assert len(required) == 11
    print("Five emergency orders, six shared wartime focuses and three city branches checked")
    return sum(costs[key] for key in required)


def check_finance(game, loc):
    gui = read(ROOT / "interface/LAT26_treasury.gui")
    logic = read(ROOT / "common/scripted_guis/LAT26_treasury.txt")
    for key in re.findall(r'(?:text|pdx_tooltip) = "(LAT26_\w+)"', gui):
        assert key in loc, key
    for key in re.findall(r'window_name = "(\w+)"|(\w+)_click =', logic):
        assert f'name = "{key[0] or key[1]}"' in gui, key
    decisions = read(ROOT / "common/decisions/LAT26_finance.txt")
    icons = (game / "interface/decisions.gfx").read_text(encoding="utf-8-sig", errors="replace")
    for key in re.findall(r"^\t(LAT26_\w+) = \{", decisions, re.M):
        assert key in loc and key + "_desc" in loc, key
    for icon in re.findall(r"icon = (\w+)", decisions):
        assert f'GFX_decision_{icon}"' in icons, icon
    for block in re.split(r"^\tLAT26_\w+ = \{", decisions, flags=re.M)[1:]:
        if "custom_cost_trigger" in block:
            price = re.search(r"LAT26_afford_(\d+)", block)[1]
            assert "LAT26_pay_" + price in block and "LAT26_cost_" + price in loc
    triggers = read(ROOT / "common/scripted_triggers/LAT26_membership.txt")
    diplomacy = read(ROOT / "common/scripted_effects/LAT26_diplomacy.txt")
    members = re.findall(r"add_to_faction = (\w+)", diplomacy)
    assert len(set(members)) == len(members) == 38
    assert members[0] == "USA" and members[32] == "SOV"
    for name, count in (("eu", 27), ("jef", 10), ("aukus", 3), ("quad", 4), ("mercosur", 5)):
        text = triggers.split(f"LAT26_in_{name} = {{")[1].split("\n}")[0]
        assert text.count("tag = ") + text.count("LAT26_recognised = yes") == count
    print("Treasury UI references, focus prices, decision prices and seven membership lists checked")


def check_history(directory):
    def month(index):
        return json.loads((directory / f"{index}.txt").read_text(encoding="utf-8"))

    first, second, third = map(month, range(3))
    assert first["date"] == "2026.2.1" and third["date"] == "2026.4.1"
    assert len(first["countries"]["LAT"]["fully_controlled_states"]) == 8
    active = {k: v for k, v in first["countries"].items() if v.get("name")}
    diplomacy = read(ROOT / "common/scripted_effects/LAT26_diplomacy.txt")
    members = set(re.findall(r"add_to_faction = (\w+)", diplomacy))
    assert members <= active.keys(), members - active.keys()
    assert all(active[t].get("armies") for t in members)
    for roster in ("NATO membership 32", "CSTO membership 6"):
        assert any("LAT26 " + roster in line for line in first["logs"]), roster
    for report in (first, second):
        assert any("LAT26 budget" in line and "transfers 20" in line for line in report["logs"])
    print("Background armies:", sum(bool(v.get("armies")) for k, v in active.items() if k != "LAT"), "/", len(active) - 1)
    sides = {"LAT", *third["countries"]["LAT"]["enemies"]}
    assert len(sides) == 3, sides
    shares = []
    for tag in sorted(sides):
        side = third["countries"][tag]
        print(tag, side["name"], side["fully_controlled_states"], len(side["armies"]), "formations", side["enemies"])
        assert set(side["enemies"]) == sides - {tag} and side["armies"]
        row, = [line for line in third["logs"] if f"|{tag}|" in line and "LAT26 budget" in line]
        cash, net, transfers = map(int, re.search(r"cash (\d+) net (-?\d+) transfers (\d+)", row).groups())
        assert transfers == 0
        shares.append(cash - net)
    assert max(shares) - min(shares) <= 1, shares
    print("Pre-settlement cash shares (EUR millions):", shares)
    print("March split confirmed in the April snapshot")
    if (directory / "3.txt").exists():
        check_campaign_focuses(sides, first, second, third, month(3))
    else:
        check_campaign_focuses(sides, first, second, third)


def check_campaign_focuses(sides, *months):
    opening = read(ROOT / "common/national_focus/LAT26_latvia.txt")
    wartime = read(ROOT / "common/national_focus/LAT26_wartime.txt")
    shared, *trees = wartime.split("\nfocus_tree = {")
    common = set(re.findall(r"\bid = (LAT26_\w+)", shared))
    by_city = {}
    for tree in trees:
        city = int(re.search(r"controls_state = (\d+)", tree)[1])
        by_city[city] = set(re.findall(r"^\t\tid = (LAT26_\w+)", tree, re.M))
    april = months[2]["countries"]
    allowed = {}
    for tag in sides:
        city, = by_city.keys() & set(april[tag]["fully_controlled_states"])
        allowed[tag] = common | by_city[city]

    before = set()
    after = {tag: set() for tag in sides}
    for data in months:
        for line in data["logs"]:
            if not line.startswith("focus|"):
                continue
            match = re.fullmatch(r"focus\|(\w+)\|([\d.]+): completed: (LAT26_\w+)", line)
            assert match, line
            tag, stamp, key = match.groups()
            when = date(*map(int, stamp.split(".")))
            if when < date(2026, 3, 26):
                assert tag == "LAT" and f"id = {key}\n" in opening and key != "LAT26_compact", line
                before.add(key)
            else:
                assert tag in sides and key in allowed[tag], line
                after[tag].add(key)
    assert not {"LAT26_civil_authority", "LAT26_order_martial_law"} <= before
    print("Prewar focuses:", sorted(before))
    for tag, completed in after.items():
        assert not {"LAT26_dig_in", "LAT26_mobile_columns"} <= completed
        if len(months) >= 4:
            assert completed, tag
            print(tag, "wartime focuses:", sorted(completed))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--game", type=Path, default=DEFAULT)
    parser.add_argument("--history", type=Path)
    args = parser.parse_args()
    check(args.game)
    if args.history:
        check_history(args.history)
