"""Prepare machine-local HOI4 overrides and optional launcher registration."""
import argparse
import json
import re
import struct
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEFAULT = Path(r"C:\Program Files (x86)\Steam\steamapps\common\Hearts of Iron IV")


def write(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(data, encoding="utf-8", newline="\n")


def countries(game):
    # Keep country files small and avoid running 1939 focus completions in 2026.
    tags = re.findall(r"^([A-Z0-9]{3})\s*=", (game / "common/country_tags/00_countries.txt")
                      .read_text(encoding="utf-8-sig"), re.M)
    for tag in tags:
        if tag == "LAT":
            continue
        src, = (game / "history/countries").glob(tag + "*.txt")
        text = src.read_text(encoding="utf-8-sig", errors="replace")
        capital = re.search(r"^\s*capital\s*=\s*(\d+)", text, re.M)
        # PRC assigns its capital by DLC rather than using the history field.
        first = "capital = " + capital[1] if capital else ""
        if tag == "PRC":
            first = ("if = {\n\tlimit = { has_dlc = \"No Compromise, No Surrender\" }\n"
                     "\tset_capital = { state = 622 }\n\telse = { set_capital = { state = 1032 } }\n}")
        if not first:
            raise ValueError(f"No capital for {tag}")
        # A Greek organization checks this advisor token on every tick.
        if tag == "GRE":
            first += "\nrecruit_character = GRE_aristotle_onassis"
        write(ROOT / f"history/countries/{tag} - LAT26.txt",
              first + '\nset_convoys = 20\nLAT26_world_start = yes\noob = "LAT26_modern"\n')
    print(f"Prepared {len(tags)-1} background countries")


def buildings(game):
    # Province BMP pixels are BGR and the bottom row is stored first, like map Z.
    data = (game / "map/provinces.bmp").read_bytes()
    offset = struct.unpack_from("<I", data, 10)[0]
    width, height = struct.unpack_from("<ii", data, 18)
    assert height > 0 and struct.unpack_from("<H", data, 28)[0] == 24
    stride = (width * 3 + 3) & ~3
    colors = {}
    for row in (game / "map/definition.csv").read_text(encoding="latin1").splitlines():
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
        return old

    lines = []
    positions = defaultdict(dict)
    for row in (game / "map/buildings.txt").read_text(encoding="utf-8-sig").splitlines():
        if row.partition(";")[0] in ("190", "808", "810"):
            old, kind, x, y, z, angle, link = row.split(";")
            province = int(link) if kind == "floating_harbor" else at(float(x), float(z))
            dest = state(province, int(old))
            if kind == "naval_base_spawn":
                dest = {3134: 1082, 3187: 1084, 3182: 808}.get(int(float(x)), dest)
            row = ";".join([str(dest), kind, x, y, z, angle, link])
            positions[dest][kind] = (x, y, z, angle)
        lines.append(row)

    # Every new state needs its own factory locator, even on a one-province map.
    for sid, slots in positions.items():
        anchor = slots["supply_node"]
        for kind in ("arms_factory", "industrial_complex", "air_base", "anti_air_building",
                     "radar_station", "fuel_silo", "synthetic_refinery", "rocket_site_spawn",
                     "nuclear_reactor_spawn", "stronghold_network"):
            if kind not in slots:
                lines.append(";".join([str(sid), kind, *anchor, "0"]))
        if "naval_base_spawn" in slots and "dockyard" not in slots:
            lines.append(";".join([str(sid), "dockyard", *slots["naval_base_spawn"], "0"]))
        print(sid, " ".join(slots))
    assert set(positions) == {190, 808, 810, 1082, 1083, 1084}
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


def background_states(game):
    # Avoid applying 1938/39 occupations to a peacetime world. Move those dated
    # history blocks beyond this scenario, retaining the original province data.
    for path in (game / "history/states").glob("*.txt"):
        src = path.read_text(encoding="utf-8-sig", errors="replace")
        out = re.sub(r"(?m)^(\s*)19(3[89]\.\d+\.\d+\s*=)", r"\g<1>22\2", src)
        if src != out:
            target = ROOT / "history/states" / path.name
            header = "# LAT26 generated background state\n"
            if target.exists() and not target.read_text(encoding="utf-8").startswith(header):
                raise ValueError(f"Refusing to overwrite custom state {target}")
            write(target, header + out)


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
    countries(args.game)
    buildings(args.game)
    compatibility(args.game)
    background_states(args.game)
    if args.register:
        register(args.register)
