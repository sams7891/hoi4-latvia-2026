"""Add a modern section to the installed version's research window at setup."""
import re


def research(root, game, write):
    path = "common/technology_tags/00_technology.txt"
    tags = (game / path).read_text(encoding="utf-8-sig")
    start = "technology_folders = {"
    assert tags.count(start) == 1
    write(root / path, tags)

    path = "interface/countrytechtreeview.gui"
    gui = (game / path).read_text(encoding="utf-8-sig")
    def container(name):
        match = re.search(r'containerWindowType\s*=\s*\{\s*name\s*=\s*"' + name + '"', gui, re.I)
        assert match, name
        depth = 1
        for item in re.finditer(r'#[^\n]*|"[^"]*"|[{}]', gui[match.end():]):
            depth += (item[0] == "{") - (item[0] == "}")
            if not depth:
                return match.start(), match.end() + item.end()
        raise ValueError(name)

    a, b = container("industry_folder")
    base = gui[a:b]
    # The historical background and year markers are children of size_filler.
    # Shift that container and its five sibling grids/highlights as a group.
    def lower(match):
        return match[1] + str(int(match[2]) + 620)

    base, moved = re.subn(
        r'(name\s*=\s*"(?:size_filler|basic_machine_tools_tree|fuel_silos_tree|construction1_tree|highlight_industry_[12])"[^{}]*?position\s*=\s*\{[^}]*?y\s*=\s*)(\d+)',
        lower, base)
    assert moved == 6
    folder = ""
    for index, name in enumerate(("digital", "industry", "energy", "guard", "mobility")):
        x = 25 + index * 240
        folder += f'''instantTextBoxType = {{
				name = "LAT26_header_{name}"
				text = "LAT26_header_{name}"
				font = "hoi_20bs"
				position = {{ x = {x} y = 28 }}
				maxWidth = 232
				maxHeight = 32
				format = center
				alwaystransparent = yes
			}}
			gridboxtype = {{
				name = "LAT26_{name}_1_tree"
				position = {{ x = {x} y = 83 }}
				size = {{ width = 232 height = 560 }}
				slotsize = {{ width = 70 height = 56 }}
				format = "UP"
			}}
			'''
    write(root / path, gui[:a] + base[:-1] + folder + gui[b-1:])
