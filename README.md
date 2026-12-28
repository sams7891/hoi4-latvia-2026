# Latvia 2026 · Eighty-Four Days

A single-player, English-language Hearts of Iron IV scenario for the 1.20.2 series. Start a new game as Latvia on 1 January 2026. A fictional confidence vote on 26 March splits the country into three armed camps.

## Playing the opening

Open the national focus tree and take **A Hearing in the Saeima**. Follow the countdown in Decisions. After the hearing, you have ten weeks to divide between two-week projects and one-week emergency orders. Ratifying the whole compact takes 175 days. The calendar event fires after 84 days even if you ignore the tree or accelerate focus progress.

On the right, **Convene the Crisis Council** opens two mutually exclusive routes. Each takes three weeks including the council and the final EUR 40M preparation. Districts keep their supplies and records when the country splits, so the preparation benefits all three commands.

- **Order Martial Law** grants 25 command power and costs five points of stability. For 90 days it raises war support and command power gain. **Issue Reserve Call-up Lists** doubles the wartime guard muster to 1,800 reservists and 240 rifle kits.
- **Keep the Mayors in Charge** grants six points of stability and costs three points of war support. **Stock Municipal Shelters** gives two more points of stability. Opening aid stations during the war then grants eight points of stability and EUR 20M.

The economics minister can also be dismissed. Choose a public tender register and recurring lease revenue or a bank guarantee and immediate cash. The port board can train a night shift that supplies 50 trucks to Liepāja. The Rail Baltica committee can protect regional stops or sell early freight slots. Each choice takes time away from the original compact.

| Command | Starting territory | Project that helps it |
| --- | --- | --- |
| Rīga Emergency Government | Rīga, Pierīga, Vidzeme and Zemgale | Rīga Central Interchange supplies 150 trucks and 25 trains. |
| Liepāja Port Council | Liepāja and Kurzeme | The Karosta Repair Shift supplies 100 IFVs and 25 army experience. |
| Daugavpils Workers’ Congress | Daugavpils and Latgale | Daugavpils Training Guarantee adds 3,500 reservists and 500 rifle kits. |

Choose a side in **Three orders for the same train**. The fighting begins as the window opens. Pause before deciding. The AI stays with Rīga. Each side relies on territorial battalions and wheeled infantry fighting vehicles.

## Wartime focuses

Each command gets eight one-week options while fighting another Latvian government. Keep local radio on air to open aid stations or issue emergency notes worth EUR 60M. Muster the local guard to choose between four weeks of stronger district defence or lower supply consumption and faster command power gain.

The centre branch requires control of your city. The first order is free and the follow-up costs EUR 40M.

| City | First week | Follow-up |
| --- | --- | --- |
| Rīga | Guard the Daugava bridges for a fort and 15 command power | Reopen tram depots for 60 trucks and 12 IFVs |
| Liepāja | Unlock free port stores for 6,000 fuel and 45 trucks | Pay the Karosta night shift for 24 IFVs and 10 army experience |
| Daugavpils | Open the fortress armoury for 600 reservists and 260 rifle kits | Restart locomotive works for eight trains, 65 trucks and 3,000 fuel |

## Emergency government and peace

The outbreak makes international news and damages roads in six states. In **Decisions → Civil War Cabinet**, hire repair crews, evacuate families, raise donations or call up a territorial group. Rīga can reopen the government switchboard, Liepāja can charter a Danish ship and Daugavpils can recover railway stores.

Once one claimant holds all three cities at peace, the weekly check opens the capital vote. Choose Rīga, Liepāja or Daugavpils. The winner determines the reconstruction tree regardless of the capital choice. Each tree combines resettlement, repairs and a new compact with three local projects. Rīga reopens parliament, Liepāja expands Baltic freight trade and Daugavpils funds a polytechnic.

## Money and international support

The counter below command power shows treasury reserves and the estimated monthly change, in millions of euros. Click it to open the ledger. Open **Decisions → National Budget** to buy supplies, equip reserves, build workshops, pay heating bills, modernise tax collection or impose an emergency levy.

Each government starts with EUR 300M and receives EUR 20M per month plus its state taxes. Select a state to see the last estimate. Each working civilian factory contributes EUR 2M and each working infrastructure level contributes EUR 1M. Road damage cuts revenue until repairs finish.

Payroll costs EUR 2M per division each month. Wartime operations cost EUR 30M. A shortfall costs two points of stability and 15 political power. Unpaid wages lock division templates and block new call-ups. Raise an emergency levy or use **Pay Outstanding Army Wages** to pay the debt. Monthly surpluses repay arrears automatically. Reserves are capped at EUR 9,999M. The figures are game balance choices.

Open **Politics** to see unpaid wages and appoint a revenue, transport or civil defence commissioner for 35 political power. The three fictional political advisors in the regular slots cost 60 each. Open **European Union** in the cabinet panel to co-finance a six-month research exchange or reconstruction programme for EUR 60M. Members also receive the EU national spirit.

Open **Research → Industry** for five modern branches covering digital government, industrial automation, energy, land systems and transport. Each has four technologies from 2026 through 2032. Scroll down to find the original industrial research.

The Saeima hearing releases EUR 60M. Keep the listed cost of each subsequent focus in reserve until it finishes. Spending below the threshold cancels the focus. For example, the southern railway needs EUR 120M up front and refunds EUR 60M on completion through the EU programme. Berth No. 46 adds EUR 8M a month for whoever controls Liepāja.

| Agreement | Scenario benefit |
| --- | --- |
| [NATO](https://www.nato.int/en/about-us/organization/nato-member-countries) | US-led faction, staff exercises and extra army experience for Karosta |
| [CSTO](https://en.odkb-csto.org/news/news_odkb/k-godovshchine-podpisaniya-ustava-odkb/) | Russian-led faction and rapid reaction training |
| [European Union](https://european-union.europa.eu/principles-countries-history/eu-countries_en) | EUR 20M monthly, regional co-financing and the railway refund |
| [Joint Expeditionary Force](https://www.gov.uk/government/news/joint-expeditionary-force-chiefs-of-defence-meet-in-helsinki) | Winter logistics drills |
| [AUKUS](https://ministers.dfat.gov.au/minister/pat-conroy/media-release/south-australian-company-strengthen-aukus-industrial-base) | Naval engineering exchange |
| [Quad](https://www.state.gov/releases/office-of-the-spokesperson/2026/09/joint-statement-on-the-quad-tabletop-exercise-in-tokyo-to-advance-indo-pacific-logistics-network/) | Disaster relief equipment and fuel |
| [Mercosur](https://www.mercosur.int/acerca-del-mercosur/paises) | EUR 15M monthly and customs cooperation |

NATO and the CSTO use HOI4's faction system. The other five groups can overlap and unlock programmes under **International Agreements**. The scenario treats all six CSTO signatories as active.

In the fictional March crisis Latvia leaves NATO and suspends EU and JEF programmes. Each regional government takes a rounded third of the treasury and Rīga keeps the remainder. The side holding all three cities at peace can spend EUR 80M to restore the Latvian seat while the US leads NATO.

## Install

Download and extract the repository. A fresh checkout needs one preparation pass. Python 3.10 or later reads a local HOI4 1.20.2 installation and writes the map, interface overrides and launcher descriptor. From the repository root in PowerShell, run

```powershell
$hoi = Join-Path ([Environment]::GetFolderPath("MyDocuments")) "Paradox Interactive\Hearts of Iron IV"
python tools/LAT26_prepare.py --register "$hoi"
python tools/LAT26_check.py
```

For another Steam library, supply `--game "path to Hearts of Iron IV"` to both scripts. Re-run preparation after updating the generator. Enable **Latvia 2026 - Eighty-Four Days** alone in a launcher playset. Start a fresh campaign for the new province map.

## Scope and files

- `descriptor.mod`, `common/bookmarks/LAT26_january.txt` and `common/defines/LAT26_dates.lua` define the 2026–2046 scenario and isolate historical scripts.
- `history/states/` contains five intentional Latvian overrides and the three additions 1082–1084. City provinces 9340, 9262 and 310 are single-province states. All 29 original Latvian provinces are retained. Populations and factory counts are gameplay estimates.
- `common/national_focus/`, `common/continuous_focus/`, `common/decisions/`, `common/on_actions/`, `common/scripted_triggers/`, `common/scripted_effects/` and `events/` implement the opening, war and recovery. Latvia and its claimants have 50 unique focuses. Other countries have empty focus trees.
- `history/countries/LAT - Latvia.txt`, `history/units/`, `common/units/` and `interface/LAT26_units.gfx` define the armies and equipment. Other countries use placeholder governments and start with four ground formations. The scenario retains historical population and industry estimates outside edited states, legacy research, aircraft and ships.
- `tools/LAT26_world.py`, `tools/LAT26_labels.py` and `tools/LAT26_provinces.py` produce 198 starting countries and 17 additional states outside Latvia. The map uses approximate peacetime borders. Ukraine includes Crimea, Taiwan and Kosovo are separately playable, and Western Sahara is separate. The Korean border, West Bank and Gaza, and several islands follow coarse province boundaries. The six new provinces for Andorra, Liechtenstein, Monaco, San Marino, Tonga and Vatican City are enlarged for playability.
- `common/technologies/LAT26_modern.txt`, `interface/LAT26_modern.gfx` and `tools/LAT26_research.py` supply the modern research section. The script positions the original industry grid below it.
- `common/characters/LAT26_advisors.txt`, `common/ideas/LAT26_government.txt` and `interface/LAT26_politics.gui` provide the political advisors, appointed commissioners, EU panel and state revenue display.
- `interface/LAT26_treasury.gui`, `common/scripted_guis/` and `common/scripted_localisation/` provide the counter, ledger and membership labels. The finance and diplomacy scripts live alongside the crisis scripts in `common/`.
- `localisation/english/` supplies the English text. The mod reuses game icons, generic portraits, unit models and a period bookmark illustration. Liepāja uses the three city flag sizes supplied in the [earlier Latvia mod](https://github.com/sams7891/hoi4_latvia_mod/tree/master/gfx/flags). Additional flags use [flag-icons 7.3.2](https://github.com/lipis/flag-icons) under the [MIT license](gfx/flags/flag-icons-LICENSE.txt).
- `tools/LAT26_prepare.py` generates local copies of building positions, background country files, dated state overrides, script enums, title styles and inactive WWII identifiers. Those generated files are excluded from Git. The inactive IDs satisfy references in vanilla characters, ideas and interface conditions.
- `tools/LAT26_check.py` checks the province partition, script braces, localisation, sprite references, focus prices, membership lists, timing and player handover references. With `--history "$hoi\history_dump"` it also checks the February through April snapshots from a fresh `-debug -hands_off` run. Let it run to 1 May to check wartime focus completions for all three commands.

## Test results

An unattended HOI4 1.20.2.1 run recorded 32 NATO members, six CSTO members, 27 EU spirits and ground forces in all 198 countries. The three commands split on 26 March, used the territorial call-up decision and completed wartime focuses. Liepāja's initial tax estimate was EUR 7M.

In an accelerated debug run the arrears spirit persisted through two missed payrolls and a partial payment, then cleared on full repayment. A forced Liepāja victory activated its reconstruction tree. The AI completed the civilian transition and road repairs, restored recognition and received EU funding again.

HOI4 reported internal trade influence, theatre and division naming assertions during simulation. The campaign continued. Manual verification still covers the interactive side switch, recruitment buttons, all capital choices, map placement and interface layout at different resolutions.

## Manual test

Launch with `-debug` and the mod enabled. Start as Latvia, verify the city map labels and inspect the focus and decision screens. Before unpausing, click the EUR 300M counter. Check for EU, NATO and JEF membership and close the ledger. Buy a motor pool for EUR 60M and check that EUR 240M remains. Save just before the March vote and try each option from the same save. Check the controlled side, its capital, cash balance and two enemies. For a quick handover test, enter `event lat26.3 LAT` in a fresh campaign. Review `logs/error.log` and `logs/game.log` in the HOI4 documents folder.

Save after convening the council to try both emergency routes. Check the martial law spirit in Politics and the wartime muster or aid station reward in the focus tree. Confirm that losing the city cancels an active city order and that peace closes the wartime options.

## Inspiration

The cabinet, politicians and conflict are fictional. The focus branches draw on the [OECD’s 2026 Latvia survey](https://www.oecd.org/en/publications/oecd-economic-surveys-latvia-2026_34d15460-en/full-report/strengthening-fiscal-sustainability-and-economic-growth_64ae73fe.html), [Liepāja’s industrial park](https://liepaja-sez.lv/en/news-1/liepaja-industrial-park-development-continues-with-site-remediation/), [Berth No. 46](https://liepaja-sez.lv/en/home/decisions-adopted-by-the-liepaja-sez-board-on-19-august/) and [Rail Baltica’s southern section and Iecava site](https://www.railbaltica.org/news/green-light-for-large-scale-construction-works-on-the-rail-baltica-mainline-in-latvia/).
