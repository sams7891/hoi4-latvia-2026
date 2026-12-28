"""2026 scenario geography. Numbers are HOI4 1.20.2 state and province IDs."""
import re
from collections import defaultdict
from LAT26_provinces import MICRO

# Tag, flag, capital, display name, states acquired from the historical map.
# An asterisk denotes a country without a vanilla tag.
ROSTER = """
GER de 64 Germany
ENG gb 126 United_Kingdom
FRA fr 16 France
SOV ru 219 Russia 763 146 147 722 329 537 555
POL pl 10 Poland 5 63 66 67 68
LIT lt 784 Lithuania 784
CZE cz 9 Czechia
SLO sk 70 Slovakia 70 71 664
SLV si 853 Slovenia 853 102
CRO hr 109 Croatia 109 103 163 852
BOS ba 104 Bosnia_and_Herzegovina 104 804
SER rs 107 Serbia 45 107 108 764 803
KOS xk 802 Kosovo 802
MNT me 105 Montenegro 105
MAC mk 106 North_Macedonia 106 970
GRE gr 47 Greece 164
TUR tr 49 Türkiye 799
BUL bg 48 Bulgaria 77
MLT mt 116 Malta 116
CYP cy 183 Cyprus 183
UKR ua 202 Ukraine 73 89 91 93 137 192 193 196 197 198 199 200 201 202 203 221 225 226 227 228 259 766
MOL md 78 Moldova 78 834
BLR by 206 Belarus 206 94 95 96 194 204 207 241
ARM am 230 Armenia 230
GEO ge 231 Georgia 231 826
AZR az 229 Azerbaijan 229
KAZ kz 590 Kazakhstan 586 402 404 406 407 583 587 588 589 590 881 882
UZB uz 405 Uzbekistan 405 585 823 830 831
TMS tm 584 Turkmenistan 584 832
KYR kg 732 Kyrgyzstan 732
TAJ tj 742 Tajikistan 742
PRC cn 608 China 326 609 728 729 745
FOR tw 524 Taiwan 524
KOR kr 525 South_Korea 525 1029 1030 1031
*NKR kp 527 North_Korea 527 1028
RAJ in 439 India 320 321 733
PAK pk 440 Pakistan 440 442 443 444 445 787 987 988 989 1012
BAN bd 430 Bangladesh 430
SRL lk 422 Sri_Lanka 422
MLD mv 281 Maldives 281
BRM mm 995 Myanmar
SIA th 1076 Thailand
VIN vn 671 Vietnam 286 671 1017 1066
CAM kh 741 Cambodia 741 1067
LAO la 670 Laos 670 1068 1069
MAL my 336 Malaysia 1065
BRN bn 1023 Brunei 1023
SNG sg 1021 Singapore 1021
INS id 1058 Indonesia
TML tl 721 Timor-Leste 721
ISR il 454 Israel 454
PAL ps 1085 Palestine
BHR bh 1014 Bahrain 1014
QAT qa 765 Qatar 765
UAE ae 658 United_Arab_Emirates 658
YEM ye 293 Yemen 659 906 992
PER ir 266 Iran
EGY eg 907 Egypt 446 447 452 453 456 457 552 907
LBA ly 448 Libya 273 448 449 450 451 661 662 663
TUN tn 458 Tunisia 458 665
ALG dz 459 Algeria 459 460 513 514
MOR ma 461 Morocco 290 461 462 783
WES eh 699 Western_Sahara 699
SUD sd 551 Sudan 549 551 767 883 886 887
*SSD ss 885 South_Sudan 884 885
ERI er 550 Eritrea 550
ETH et 271 Ethiopia 908
DJI dj 268 Djibouti 268
SOM so 559 Somalia 269 559 844
SEN sn 272 Senegal 272
MRT mr 557 Mauritania 557 786
MLI ml 556 Mali 556 782 898 899
NGR ne 781 Niger 781
CHA td 774 Chad 774 775
GAM gm 701 The_Gambia 701
GNB gw 296 Guinea-Bissau 296
GNA gn 780 Guinea 780
SIE sl 700 Sierra_Leone 700
IVO ci 779 Côte_d’Ivoire 779
VOL bf 778 Burkina_Faso 778
GHA gh 274 Ghana 274
TOG tg 777 Togo 777
DAH bj 776 Benin 776
NGA ng 900 Nigeria 558 900 901 902
CMR cm 773 Cameroon 773
CAR cf 660 Central_African_Republic 660
EQG gq 297 Equatorial_Guinea 297
GAB ga 539 Gabon 539
RCG cg 772 Republic_of_the_Congo 772
COG cd 295 DR_Congo 295 538 718 888 889 890
UGA ug 548 Uganda 548
KEN ke 547 Kenya 547 903 904 905
RWA rw 768 Rwanda 768
BRD bi 769 Burundi 769
TZN tz 546 Tanzania 546
ANG ao 540 Angola 540 796 892
ZAM zm 771 Zambia 771 981
MLW mw 770 Malawi 770
MZB mz 544 Mozambique 544 891 896 897
ZIM zw 545 Zimbabwe 545
BOT bw 542 Botswana 542
NMB na 541 Namibia 541 893 894 895
*LSO ls 1086 Lesotho
*ESW sz 1087 Eswatini
MAD mg 543 Madagascar 543
*MUS mu 707 Mauritius 707
*SYC sc 709 Seychelles 709
*COM km 708 Comoros 708
*STP st 705 São_Tomé_and_Príncipe 705
CBV cv 702 Cabo_Verde 702
CAN ca 276 Canada 331 332
USA us 361 United_States 646
PAN pa 304 Panama 685
GYA gy 687 Guyana 687
SUR sr 309 Suriname 309
BAH bs 690 Bahamas 690 693
BLZ bz 311 Belize 311
JAM jm 689 Jamaica 689
TRI tt 691 Trinidad_and_Tobago 691
*BRB bb 692 Barbados 692
*LCA lc 1088 Saint_Lucia
*VCT vc 1089 Saint_Vincent_and_the_Grenadines
*GRD gd 1090 Grenada
*KNA kn 308 Saint_Kitts_and_Nevis 308
*DMA dm 1091 Dominica
*ATG ag 1092 Antigua_and_Barbuda
AST au 285 Australia 711 712
PNG pg 523 Papua_New_Guinea 523 737 979 1070 1073
FIJ fj 636 Fiji 636
VAN vu 1071 Vanuatu 1071
SOL sb 634 Solomon_Islands 634 734
SAM ws 726 Samoa 726
PLU pw 647 Palau 647
FSM fm 684 Micronesia 684
*MHL mh 633 Marshall_Islands 633
*KIR ki 639 Kiribati 639 642 727
*TUV tv 643 Tuvalu 643
*NRU nr 725 Nauru 725
*VAT va 1096 Vatican_City
*SMR sm 1097 San_Marino
*LIE li 1098 Liechtenstein
*MCO mc 1099 Monaco
*AND ad 1100 Andorra
*TON to 1101 Tonga
"""
NATIONS = {}
EXTRA = set()
OWNERS = {}
for row in ROSTER.strip().splitlines():
    key, code, capital, name, *ids = row.split()
    tag = key.strip("*")
    if key.startswith("*"):
        EXTRA.add(tag)
    NATIONS[tag] = (code, int(capital), name.replace("_", " "))
    for sid in map(int, ids):
        assert sid not in OWNERS
        OWNERS[sid] = tag

# Parent state, owner, name, provinces, population estimate, building anchor (x,z).
SPLITS = {
    1085: (454, "PAL", "West Bank and Gaza", [1086, 4088], 5300000, (3356, 1172)),
    1086: (719, "LSO", "Lesotho", [4556], 2300000, (3247, 167)),
    1087: (719, "ESW", "Eswatini", [7900], 1250000, (3298, 218)),
    1088: (692, "LCA", "Saint Lucia", [13009], 180000, (1855, 1092)),
    1089: (692, "VCT", "Saint Vincent", [379], 101000, (1851, 1081)),
    1090: (692, "GRD", "Grenada", [11106], 117000, (1843, 1063)),
    1091: (308, "DMA", "Dominica", [7123], 66000, (1849, 1118)),
    1092: (694, "ATG", "Antigua and Barbuda", [13084], 94000, (1822, 1161)),
    1093: (80, "UKR", "Northern Bukovyna", [577], 890000, (3211, 1486)),
    1094: (1029, "NKR", "Kangwon", [11958, 4004, 1148], 1400000, (4806, 1288)),
    1095: (736, "SLV", "Slovenian Littoral", [11595, 599], 230000, (3025, 1434)),
}
PORTS = {(308,1850):1091, (692,1850):1089, (692,1843):1090, (692,1853):1088,
         (694,1824):1092, (1029,4804):1094, (454,3345):1085, (1029,4812):1094}
ISLAND_PORTS = {}
for pid, tag, name, population, old, _, x, y, terrain, sea in MICRO:
    sid = NATIONS[tag][1]
    SPLITS[sid] = (None, tag, name, [pid], population, (x, 2047-y))
    if sea:
        ISLAND_PORTS[sid] = sea

MOVED = {p: sid for sid, (_, _, _, provs, _, _) in SPLITS.items() for p in provs}
PARENTS = {entry[0] for entry in SPLITS.values() if entry[0] is not None}
MAINLAND = "CHI MAN MEN YUN GXC SHX XSM TIB SIK".split()
HEADER = "# LAT26 generated background state\n"


def scenario_history(text):
    # DLC-specific transfers can take place before the new owners are initialized.
    # Skip complete conditional and dated blocks, including nested effects.
    start = re.compile(r"(?im)^\s*(?:19\d\d\.\d+\.\d+|if|else_if|else)\s*=\s*\{")
    while match := start.search(text):
        depth = 1
        for index in range(match.end(), len(text)):
            depth += (text[index] == "{") - (text[index] == "}")
            if not depth:
                text = text[:match.start()] + "\n" + text[index+1:]
                break
        else:
            raise ValueError("Unbalanced historical effect")
    return re.sub(r"\b(?:set_demilitarized_zone|start_resistance|set_resistance|set_compliance)\s*=\s*\w+", "", text)


def state_setup(root, game, write):
    owners = defaultdict(set)
    for path in (game / "history/states").glob("*.txt"):
        src = path.read_text(encoding="utf-8-sig", errors="replace")
        clean = re.sub(r"#[^\n]*", "", src)
        sid = int(re.search(r"\bid\s*=\s*(\d+)", clean)[1])
        old = re.search(r"\bowner\s*=\s*(\w+)", clean)[1]
        tag = OWNERS.get(sid, "PRC" if old in MAINLAND else old)
        owners[tag].add(sid)
        if old == "LAT":
            continue
        out = scenario_history(clean)
        if out == clean:
            out = src
        if old != tag or sid in PARENTS or tag == "PRC":
            out = re.sub(r"#[^\n]*", "", out)
            out = re.sub(r"\b(?:add_core_of|add_claim_by|controller|start_resistance|set_resistance|set_compliance)\s*=\s*\w+", "", out)
            out = re.sub(r"\bowner\s*=\s*\w+", f"owner = {tag}\n\t\tadd_core_of = {tag}", out, count=1)
        if sid in PARENTS:
            def keep(match):
                return "provinces = { " + " ".join(p for p in match[1].split() if int(p) not in MOVED) + " }"
            out = re.sub(r"\bprovinces\s*=\s*\{([^}]+)\}", keep, out)
            for p, dest in MOVED.items():
                if SPLITS[dest][0] == sid:
                    out = re.sub(rf"\bvictory_points\s*=\s*\{{\s*{p}\s+\d+\s*\}}", "", out)
                    out = re.sub(rf"\b{p}\s*=\s*\{{[^{{}}]*\}}", "", out)
        if out != src:
            target = root / "history/states" / path.name
            if target.exists() and not target.read_text(encoding="utf-8").startswith(HEADER):
                raise ValueError(f"Refusing to overwrite custom state {target}")
            write(target, HEADER + out)

    for sid, (_, tag, _, provinces, population, _) in SPLITS.items():
        owners[tag].add(sid)
        port = ""
        if sid in PORTS.values() or sid in ISLAND_PORTS:
            port = f"\n\t\t\t{provinces[-1]} = {{ naval_base = 1 }}"
        write(root / f"history/states/{sid}-LAT26world.txt", HEADER + f'''state = {{
	id = {sid}
	name = "STATE_{sid}"
	manpower = {population}
	state_category = rural
	history = {{
		owner = {tag}
		add_core_of = {tag}
		victory_points = {{ {provinces[0]} 3 }}
		buildings = {{
			infrastructure = 2{port}
		}}
	}}
	provinces = {{ {" ".join(map(str, provinces))} }}
}}
''')
    for tag, (_, capital, _) in NATIONS.items():
        assert capital in owners[tag], (tag, capital, owners[tag])
    print(f"{len(owners)} starting countries, {len(SPLITS)} additional border states")
    return owners
