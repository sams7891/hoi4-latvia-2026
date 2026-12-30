# AGENTS.md

Guidance for AI coding agents working on this Hearts of Iron IV mod.

## Before you change anything

- Read `descriptor.mod` for the mod name, `supported_version` and any `replace_path` entries.
- Search the mod for existing tags, IDs, namespaces and naming prefixes. Follow them.
- Check syntax against the vanilla game files and the `documentation/` folder in the game install. Never invent triggers, effects or modifiers.
- If the game files are not available to you, say which syntax you could not verify.

## Layout

| Path | Contents |
|---|---|
| `common/national_focus/` | Focus trees |
| `common/ideas/` | National spirits, laws, advisors |
| `common/decisions/` | Decisions (categories in `categories/`) |
| `common/country_tags/` | Tag definitions |
| `common/countries/` | Country colors and graphical culture |
| `common/characters/` | Leaders, advisors, commanders |
| `common/on_actions/` | Event hooks |
| `common/scripted_effects/`, `common/scripted_triggers/` | Reusable script |
| `events/` | Events |
| `history/countries/`, `history/states/`, `history/units/` | Start setup |
| `localisation/` | Display text |
| `interface/` | GUI and sprite definitions (`.gui`, `.gfx`) |
| `gfx/` | Images |
| `map/` | Provinces and map data |

Only create the folders the mod needs.

## Script conventions

- Indent with tabs and keep braces balanced.
- Comment with `#`, in the same language as the surrounding file.
- Save script files as UTF-8 without BOM.
- Prefix new IDs and filenames with the mod's prefix or country tag to avoid collisions.
- Declare `add_namespace` at the top of each event file. Event IDs are `namespace.number`.
- Put repeated logic in scripted effects or triggers.
- Avoid unnecessary `on_daily` hooks and broad `every_country` loops, which cost performance.
- A file with the same path and name as a vanilla file replaces it entirely. Do this only on purpose.

## Localisation

- Files must be **UTF-8 with BOM**.
- Filenames end in `_l_<language>.yml`, for example `mymod_focus_l_english.yml`.
- The first line is the matching header, for example `l_english:`.
- Each entry is indented by one space: ` my_key: "Text"`
- Every new focus, idea, decision, event and option needs its keys, including `_desc` where used.
- Preserve Latvian characters (ā, č, ē, ģ, ī, ķ, ļ, ņ, š, ū, ž) exactly.

## Graphics

- Flags are TGA files named after the tag: `gfx/flags/` (82x52), `gfx/flags/medium/` (41x26), `gfx/flags/small/` (10x7).
- Register new icons in an `interface/*.gfx` file with a `GFX_` name.
- Do not generate or overwrite binary assets unless asked. List missing ones instead.

## Testing

There is no build step. Test in game:

1. Launch HOI4 with the `-debug` launch option and the mod enabled.
2. Check `Documents/Paradox Interactive/Hearts of Iron IV/logs/error.log` for new errors.
3. Trigger the changed content with console commands such as `event <id>`, `tag <TAG>` or `focus.autocomplete`.
4. Confirm that no raw localisation keys or missing icons appear.

Do not claim a change works unless it was tested. Otherwise, say it is untested.

## Boundaries

- Never edit files in the base game install.
- Do not renumber or rename existing IDs without being asked, as this can break saves and references.
- Keep each change focused and list the files you touched.

## Project memory

Read `.agents/context.md` before starting. Update it with the project-memory skill.
