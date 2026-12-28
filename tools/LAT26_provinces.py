"""Small independent countries on the 1.20.2 map. Coordinates are top-down pixels."""
import re
import struct

# Province, tag, display name, population, old province, region, centre, terrain, port sea.
MICRO = (
    (13414, "VAT", "Vatican City", 800, 9904, 23, 3005, 687, "urban", 0),
    (13415, "SMR", "San Marino", 34000, 9924, 23, 2996, 648, "hills", 0),
    (13416, "LIE", "Liechtenstein", 40000, 6680, 21, 2956, 588, "mountain", 0),
    (13417, "MCO", "Monaco", 39000, 3928, 20, 2910, 659, "urban", 8918),
    (13418, "AND", "Andorra", 87000, 6931, 20, 2832, 672, "mountain", 0),
    (13419, "TON", "Tonga", 105000, 8980, 178, 85, 1695, "plains", 8980),
)


def province_map(root, game, write):
    source, target = game / "map", root / "map"
    target.mkdir(exist_ok=True)
    table = (source / "definition.csv").read_text(encoding="latin1").splitlines()
    table[8980] = table[8980].replace(";sea;false;", ";sea;true;")
    stacks = (source / "unitstacks.txt").read_text(encoding="utf-8-sig").splitlines()
    for index, row in enumerate(stacks):
        if row.startswith(("11623;5;", "11623;26;")):
            stacks[index] = row.replace("1474.00;9.50;730.50", "2952.00;12.50;1462.50")
        if row.startswith(("6680;6;", "6680;27;")):
            stacks[index] = row.replace("1478.50;9.50;730.50", "2959.00;12.50;1463.50")
    images = {}
    regions = {}
    for name in ("provinces", "terrain", "heightmap"):
        data = bytearray((source / (name + ".bmp")).read_bytes())
        assert struct.unpack_from("<ii", data, 18) == (5632, 2048)
        depth = struct.unpack_from("<H", data, 28)[0] // 8
        assert depth == (3 if name == "provinces" else 1)
        images[name] = (data, struct.unpack_from("<I", data, 10)[0], depth)
    for pid, tag, _, _, old, region, x, y, terrain, sea in MICRO:
        assert len(table) == pid
        rgb = (251, 3, 5 + pid - 13414)
        color = ";".join(map(str, rgb))
        assert not any(row.partition(";")[2].startswith(color + ";") for row in table)
        continent = 6 if tag == "TON" else 1
        table.append(f"{pid};{color};land;{str(bool(sea)).lower()};{terrain};{continent}")
        before = bytes(map(int, table[old].split(";")[1:4]))[::-1]
        radius = 3 if tag == "TON" else 2
        for dy in range(-radius, radius+1):
            for dx in range(-radius, radius+1):
                if dx*dx + dy*dy > radius*radius + 1:
                    continue
                pixel = (2047-y-dy)*5632 + x + dx
                data, offset, _ = images["provinces"]
                pos = offset + pixel*3
                if data[pos:pos+3] != before:
                    continue
                data[pos:pos+3] = bytes(reversed(rgb))
                if tag == "TON":
                    for image, value in (("terrain", 11), ("heightmap", 115)):
                        plane, base, _ = images[image]
                        plane[base+pixel] = value
        regions.setdefault(region, []).append(str(pid))
        for index in range(39):
            stacks.append(f"{pid};{index};{x}.50;10.00;{2047-y}.50;0.00;0.16")
    for region, ids in regions.items():
        path, = (source / "strategicregions").glob(f"{region}-*.txt")
        text = path.read_text(encoding="utf-8-sig")
        text, count = re.subn(r"\bprovinces\s*=\s*\{", lambda m: m[0] + "\n\t\t" + " ".join(ids) + "\n", text)
        assert count == 1
        write(target / "strategicregions" / path.name, text)
    for name, (data, _, _) in images.items():
        (target / (name + ".bmp")).write_bytes(data)
    write(target / "definition.csv", "\n".join(table) + "\n")
    write(target / "unitstacks.txt", "\n".join(stacks) + "\n")
