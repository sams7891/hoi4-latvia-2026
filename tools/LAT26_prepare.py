"""Prepare machine-local HOI4 overrides and optional launcher registration."""
import argparse
import json
import re
import struct
from collections import defaultdict
from pathlib import Path

from LAT26_world import EXTRA, NATIONS, MOVED, PARENTS, PORTS, SPLITS, ISLAND_PORTS, state_setup
from LAT26_provinces import province_map

ROOT = Path(__file__).resolve().parents[1]
DEFAULT = Path(r"C:\Program Files (x86)\Steam\steamapps\common\Hearts of Iron IV")


def write(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(data, encoding="utf-8", newline="\n")


def countries(game, owners):
    # Keep country files small and avoid running 1939 focus completions in 2026.
    tags = re.findall(r"^([A-Z0-9]{3})\s*=", (game / "common/country_tags/00_countries.txt")
                      .read_text(encoding="utf-8-sig"), re.M)
    assert EXTRA.isdisjoint(tags)
    tags += sorted(EXTRA)
    for tag in tags:
        if tag == "LAT":
            continue
        if tag in NATIONS:
            capital = NATIONS[tag][1]
        else:
            src, = (game / "history/countries").glob(tag + "*.txt")
            text = src.read_text(encoding="utf-8-sig", errors="replace")
            capital = int(re.search(r"^\s*capital\s*=\s*(\d+)", text, re.M)[1])
        if tag in owners and capital not in owners[tag]:
            capital = min(owners[tag])
        first = f"capital = {capital}"
        # Vanilla organizations reference these characters when selected.
        if tag == "GRE":
            first += "\nrecruit_character = GRE_aristotle_onassis"
        if tag == "NZL":
            first += "\nrecruit_character = NZL_leslie_lefeaux"
        write(ROOT / f"history/countries/{tag} - LAT26.txt",
              first + '\nset_convoys = 20\nLAT26_world_start = yes\noob = "LAT26_modern"\n')
    print(f"Prepared {len(tags)-1} background countries")


def buildings(game):
    # Province BMP pixels are BGR and the bottom row is stored first, like map Z.
    data = (ROOT / "map/provinces.bmp").read_bytes()
    offset = struct.unpack_from("<I", data, 10)[0]
    width, height = struct.unpack_from("<ii", data, 18)
    assert height > 0 and struct.unpack_from("<H", data, 28)[0] == 24
    stride = (width * 3 + 3) & ~3
    colors = {}
    for row in (ROOT / "map/definition.csv").read_text(encoding="latin1").splitlines():
        p, r, g, b, *_ = row.split(";")
        if p.isdigit():
            colors[bytes([int(b), int(g), int(r)])] = int(p)

    def at(x, z):
        i = offset + int(z) * stride + int(x) * 3
        return colors.get(data[i:i+3])

    def state(p, old):
        if p == 9262:
            return 1082
        if p == 310:
            return 1083
        if p in (9240, 10323):
            return 1084
        return MOVED.get(p, old) if old in PARENTS else old

    lines = []
    positions = defaultdict(dict)
    for row in (game / "map/buildings.txt").read_text(encoding="utf-8-sig").splitlines():
        key = row.partition(";")[0]
        # Move any locator covered by a new enclave to nearby land in its parent.
        if key in {"2", "161", "848", "851", "31"}:
            fields = row.split(";")
            x, z = float(fields[2]), float(fields[4])
            if (at(x, z) or 0) >= 13414:
                fields[2], fields[4] = {
                    "2": ("3008", "1360"), "161": ("2999", "1400"),
                    "848": ("2959", "1462"), "851": ("2907", "1389"),
                    "31": ("2835", "1378")
                }[key]
                row = ";".join(fields)
        if key.isdigit() and int(key) in PARENTS | {190, 808, 810}:
            old, kind, x, y, z, angle, link = row.split(";")
            province = int(link) if kind == "floating_harbor" else at(float(x), float(z))
            dest = state(province, int(old))
            if kind == "naval_base_spawn":
                dest = PORTS.get((int(old), round(float(x))), int(old)) if int(old) in PARENTS else {3134: 1082, 3187: 1084, 3182: 808}.get(int(float(x)), dest)
            row = ";".join([str(dest), kind, x, y, z, angle, link])
            positions[dest][kind] = (x, y, z, angle)
        lines.append(row)

    # Every new state needs its own factory locator, even on a one-province map.
    for sid, (_, _, _, _, _, (x, z)) in SPLITS.items():
        if sid in ISLAND_PORTS:
            port = (str(x), "9.50", str(z - (1 if sid == 1099 else 2)), "0")
            lines.append(";".join([str(sid), "naval_base_spawn", *port, str(ISLAND_PORTS[sid])]))
            positions[sid]["naval_base_spawn"] = port
        positions[sid].setdefault("anchor", (str(x), "10.0", str(z), "0"))
    for sid, slots in positions.items():
        anchor = slots.get("supply_node") or slots.get("anchor") or next(iter(slots.values()))
        for kind in ("supply_node", "arms_factory", "industrial_complex", "air_base", "anti_air_building",
                     "radar_station", "fuel_silo", "synthetic_refinery", "rocket_site_spawn",
                     "nuclear_reactor_spawn", "stronghold_network"):
            if kind not in slots:
                lines.append(";".join([str(sid), kind, *anchor, "0"]))
        if "naval_base_spawn" in slots and "dockyard" not in slots:
            lines.append(";".join([str(sid), "dockyard", *slots["naval_base_spawn"], "0"]))

    assert set(positions) == {190, 808, 810, 1082, 1083, 1084} | PARENTS | SPLITS.keys()
    write(ROOT / "map/buildings.txt", "\n".join(lines))


def compatibility(game):
    # Keep identifiers used in vanilla character and UI conditions valid without
    # assigning any of the historical focuses/decisions or their effects.
    common = game / "common"
    ids = set()
    for path in (common / "national_focus").glob("*.txt"):
        src = re.sub(r"#[^\n]*", "", path.read_text(encoding="utf-8-sig", errors="replace"))
        ids.update(re.findall(r'\b(?:shared_focus|joint_focus|focus)\s*=\s*\{\s*id\s*=\s*"?([\w-]+)', src))
    write(ROOT / "common/national_focus/LAT26_inactive.txt", "".join(
        "shared_focus = { id = " + key + " icon = GFX_goal_generic_national_unity "
        "x = 0 y = 0 cost = 1 available = { always = no } completion_reward = { } }\n"
        for key in sorted(ids)))
    styles = (common / "national_focus/00_titlebar_styles.txt").read_text(encoding="utf-8-sig")
    write(ROOT / "common/national_focus/00_titlebar_styles.txt", styles)

    decisions, missions = set(), set()
    for path in (common / "decisions").glob("*.txt"):
        src = re.sub(r"#[^\n]*", "", path.read_text(encoding="utf-8-sig", errors="replace"))
        depth, current = 0, None
        for match in re.finditer(r'("[^"]*"|\w+)\s*=\s*\{|days_mission_timeout\s*=|[{}]', src):
            if match[0].startswith("days_mission_timeout"):
                if current:
                    missions.add(current)
                continue
            if depth == 1 and match[1]:
                current = match[1].strip('"')
                if "_" in current:
                    decisions.add(current)
            if depth == 2 and current and match[1] == "activation":
                missions.add(current)
            depth += -1 if match[0] == "}" else 1
    write(ROOT / "common/decisions/LAT26_inactive.txt", "LAT26_inactive = {\n" + "".join(
        "\t" + key + " = { allowed = { always = no } "
        + ("days_mission_timeout = 30 activation = { always = no } " if key in missions else "") + "}\n"
        for key in sorted(decisions)) + "}\n")
    print(f"Registered {len(ids)} unassigned focus IDs and {len(decisions)} disabled decisions")
    enums = (common / "script_enums.txt").read_text(encoding="utf-8-sig")
    line = "script_enum_equipment_bonus_type = {"
    assert enums.count(line) == 1
    write(ROOT / "common/script_enums.txt", enums.replace(
        line, line + "\n\tLAT26_rifle_kit\n\tLAT26_wheeled_ifv\n\tLAT26_logistics_truck"))


def border_files(game):
    colors = (game / "common/countries/colors.txt").read_text(encoding="utf-8-sig")
    tags = []
    # Reuse neighbouring name pools for small tags that lack one in vanilla.
    pools = (game / "common/names/00_names.txt").read_text(encoding="utf-8-sig")
    extra_names = []
    sources = {"VAT": "ITA", "SMR": "ITA", "MCO": "FRA", "LIE": "GER",
               "AND": "SPR", "NKR": "KOR", "COM": "FRA", "STP": "POR",
               "ESW": "SAF", "LSO": "SAF", "SSD": "SUD"}
    for i, tag in enumerate(sorted(EXTRA)):
        color = " ".join(str(55 + i * c % 167) for c in (71, 37, 127))
        donor = sources.get(tag, "ENG")
        pool = re.search(rf"(?ms)^{donor}\s*=\s*(\{{.*?^\}})", pools)
        if not pool:
            pool = re.search(r"(?ms)^ENG\s*=\s*(\{.*?^\})", pools)
        extra_names.append(f"{tag} = " + pool[1])
        tags.append(f'{tag} = "countries/LAT26_{tag}.txt"')
        colors += f"\n{tag} = {{ color = rgb {{ {color} }} color_ui = rgb {{ {color} }} }}\n"
        write(ROOT / f"common/countries/LAT26_{tag}.txt",
              "graphical_culture = western_european_gfx\ngraphical_culture_2d = western_european_2d\n"
              + f"color = {{ {color} }}\n")
    write(ROOT / "common/country_tags/LAT26_countries.txt", "\n".join(tags) + "\n")
    write(ROOT / "common/countries/colors.txt", colors)
    write(ROOT / "common/names/LAT26_pools.txt", "\n".join(extra_names))
    keys = {}
    for tag, (_, _, name) in NATIONS.items():
        for suffix in ("", "_DEF", "_democratic", "_democratic_DEF"):
            keys[tag + suffix] = name
        if tag in EXTRA:
            keys[tag + "_ADJ"] = keys[tag + "_democratic_ADJ"] = name
    for sid, (_, _, name, *_) in SPLITS.items():
        keys[f"STATE_{sid}"] = name
    from LAT26_labels import LABELS
    keys.update(LABELS)
    write(ROOT / "localisation/english/replace/LAT26_world_l_english.yml",
          "\ufeffl_english:\n" + "".join(f' {k}: "{v}"\n' for k, v in keys.items()))


def register(folder):
    target = folder / "mod/LAT26.mod"
    content = (ROOT / "descriptor.mod").read_text(encoding="utf-8")
    line = f'path="{ROOT.as_posix()}"'
    if target.exists() and line not in target.read_text(encoding="utf-8-sig").splitlines():
        raise FileExistsError(f"Different mod already registered at {target}")
    write(target, content.rstrip() + "\n" + line + "\n")
    print(f"Registered {target}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--game", type=Path, default=DEFAULT)
    parser.add_argument("--register", type=Path, help="HOI4 user data folder")
    args = parser.parse_args()
    version = json.loads((args.game / "launcher-settings.json").read_text(encoding="utf-8-sig"))["rawVersion"]
    if not version.startswith("1.20.2."):
        raise ValueError(f"Recheck state IDs and map positions before using version {version}")
    owners = state_setup(ROOT, args.game, write)
    countries(args.game, owners)
    border_files(args.game)
    province_map(ROOT, args.game, write)
    buildings(args.game)
    compatibility(args.game)
    from LAT26_research import research
    research(ROOT, args.game, write)
    idea_tags = Path("common/idea_tags/00_idea.txt")
    vanilla_tags = (args.game / idea_tags).read_text(encoding="utf-8-sig")
    law_categories = (ROOT / "tools/LAT26_government_laws.txt").read_text(encoding="utf-8")
    heading = "idea_categories = {"
    assert vanilla_tags.count(heading) == 1
    assert law_categories.startswith(heading)
    write(ROOT / idea_tags, vanilla_tags.replace(heading, law_categories.rstrip()[:-1], 1))
    if args.register:
        register(args.register)
