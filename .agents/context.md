## Mod facts

- Latvia 2026 - Eighty-Four Days, descriptor version 0.1.0, supports HOI4 1.20.2.*. Debug tests used 1.20.2.1.
- `LAT` is Latvia. New scripts use `LAT26_`, and crisis events use `lat26`. The two breakaways use dynamic tags and the `LAT26_WEST` and `LAT26_EAST` cosmetic tags. Rīga uses `LAT26_CENTRE`.
- Latvia has eight states. Rīga is 808 (province 9340), Liepāja is 1082 (9262), Daugavpils is 1083 (310), and Pierīga is 1084.
- The campaign starts 1 January 2026. Event `lat26.3` splits Latvia on 26 March after 84 days. The opening compact takes 175 days. Players can choose any of the three commands.
- The treasury uses millions of euros. NATO and CSTO use HOI4 factions. EU, JEF, AUKUS, Quad and Mercosur use membership triggers and decisions.
- Public commit `9177669` adds the world map, research, cabinet, finances, wartime and postwar content. There are 25 opening, 12 wartime and 13 reconstruction focuses.

## Decisions

- User approved isolating the 2026 scenario, editing provinces, moving buildings and including modern national flags. Keep the game installation untouched.
- Use the earlier [Latvia mod](https://github.com/sams7891/hoi4_latvia_mod) for inspiration, including Rail Baltica alternatives, minister reshuffles and Liepāja SEZ. The Liepāja flag assets were recovered from that project.
- Published to the [public repository](https://github.com/sams7891/hoi4-latvia-2026) on master. Remote and local commit matched after push.
- Generate vanilla-derived overrides locally with `python tools/LAT26_prepare.py`. Keep those files out of the public repository. Use `python tools/LAT26_check.py` for static checks.

## Current work

- `tools/LAT26_world.py`, `tools/LAT26_provinces.py` and `tools/LAT26_labels.py` generate 17 additional states, six new provinces (13414–13419) and place names. Start a fresh save. The game loaded 13,420 province records.
- Research → Industry has five branches with 30 modern technologies. `tools/LAT26_research.py` positions the original industry grid lower in the same window. A separate technology folder caused a crash.
- Politics has a commissioner panel, EU programmes and wages. Click a state for tax income. Monthly receipts include EUR 2M per working civilian factory and EUR 1M per working infrastructure level. Payroll costs EUR 2M per division.
- The civil war damages six states. Event `lat26.4` announces it. Weekly peace checks open `lat26.5` for the winner holding all three cities. Capital choice is independent of the winner’s recovery tree.
- A normal unattended run reached May with 198 countries, armies in each, 27 EU spirits, the March split and wartime focuses. Controlled tests verified the arrears spirit persisted through partial repayment, then cleared at zero debt. Forced Liepāja victory activated reconstruction and EU recognition.
- Fresh Git archive preparation and checks passed. The validator reported zero errors and 21 warnings including reused coordinates in separate trees, intentional overrides and capital scopes.
- Use fresh debug history for the treasury check. The March 26 log records the original balance and each share before spending or missed payroll can affect April balances. A EUR 6M balance split into three EUR 2M shares.

- The prewar Liepāja charter transfers state 1082 to an independent dynamic country with an opening focus tree. If chartered, the Free Port becomes the March western belligerent and keeps its accounts. Rīga, Liepāja and Daugavpils can request volunteers from Estonia, Lithuania and Belarus respectively. The project checker passed and the debug startup logged no new LAT26 errors. Campaign behavior and UI placement are untested.

## Open problems

- Borders are approximate. Six microstate provinces are enlarged. Most non-Latvian governments, forces, older research and population figures are placeholders.
- HOI4 has logged trade influence, army theatre and division naming assertions. Runs continued. Check interactive UI placement, manual recruitment, player handover, all three capital choices and the two other victory routes in game.
