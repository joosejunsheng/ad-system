#!/usr/bin/env python3
"""Write monster content and the two files derived from it, in step.

`data/content/monsters.json` is canonical. `data/content/monsters.csv` and
the zone tables of `docs/catalogue/encounters/MONSTER_CATALOG.md` are
regenerated from it here, so a balance tool never leaves them behind (they
had drifted on health, XP and Hearthmeadow names before decision 87).
"""

import csv
import io
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CONTENT = ROOT / "data" / "content"
CATALOGUE_PAGE = ROOT / "docs" / "catalogue" / "encounters" / "MONSTER_CATALOG.md"
# The battle record's monster_balance_version column is 64 characters and
# also holds the mock monsters' version joined with "+".
MAX_COMBINED_VERSION = 64


def csv_cell(monster, column):
    if column == "boss_pressure":
        value = monster.get(column)
        return json.dumps(value, separators=(",", ":")) if value is not None else ""
    value = monster[column]
    if column == "counter_tags":
        return json.dumps(value)
    if column == "skills":
        return json.dumps(value, separators=(",", ":"))
    return str(value)


def render_csv(text, monsters):
    """Rewrite every data row from the monsters, keeping the header, the row
    order and each line's own line ending."""
    by_id = {m["monster_id"]: m for m in monsters}
    lines = text.splitlines(keepends=True)
    header = next(csv.reader([lines[0]]))
    if any(m.get("boss_pressure") is not None for m in monsters) and "boss_pressure" not in header:
        header.append("boss_pressure")
        ending = lines[0][len(lines[0].rstrip("\r\n")):]
        buffer = io.StringIO()
        csv.writer(buffer, lineterminator="").writerow(header)
        lines[0] = buffer.getvalue() + ending
    out = [lines[0]]
    for line in lines[1:]:
        body = line.rstrip("\r\n")
        ending = line[len(body):]
        row = next(csv.reader([body]))
        monster = by_id[row[header.index("monster_id")]]
        buffer = io.StringIO()
        csv.writer(buffer, lineterminator="").writerow([csv_cell(monster, column) for column in header])
        out.append(buffer.getvalue() + ending)
    return "".join(out)


def _percent(value):
    return f"{value * 100:.1f}%"


def _number(value):
    return f"{value:,.0f}" if float(value).is_integer() else f"{value:,.1f}"


def catalogue_row(monster):
    skills = "; ".join(f"{s['id']} ({s['channel']}, {s['coefficient']:.2f}×, {s['cooldown_s']:g}s)" for s in monster["skills"])
    cells = [
        monster["rank"].title(), monster["name"], monster["family"], ", ".join(monster["counter_tags"]),
        f"{monster['max_hp']:,}", _number(monster["physical_attack"]), _number(monster["magic_attack"]),
        _number(monster["defense"]), _number(monster["magic_resistance"]), _percent(monster["accuracy"]),
        _percent(monster["evasion"]), _percent(monster["crit_resistance"]), f"{monster['attack_speed']:.3f}",
        _number(monster["base_xp"]), "Solo or party 2–6" if monster["coop_allowed"] else "Solo", skills,
    ]
    return "| " + " | ".join(cells) + " |"


def render_catalogue_page(text, monsters):
    """Replace each zone section's table rows with rows from the monsters."""
    by_zone = {}
    for monster in monsters:
        by_zone.setdefault(monster["zone_name"], []).append(monster)
    out, zone, skipping = [], None, False
    for line in text.split("\n"):
        heading = re.match(r"^## \d+\. (.*)", line)
        if heading:
            zone, skipping = heading.group(1), False
        if skipping:
            if line.startswith("|"):
                continue
            skipping = False
        out.append(line)
        if zone in by_zone and line.startswith("|---"):
            out.extend(catalogue_row(m) for m in by_zone[zone])
            skipping = True
    return "\n".join(out)


def check_version(version, content=CONTENT):
    mock = json.loads((content / "mock_monsters.json").read_text())["balance_version"]
    combined = f"{version}+{mock}"
    if len(combined) > MAX_COMBINED_VERSION:
        raise ValueError(f"balance version {version!r} is too long: {combined!r} exceeds {MAX_COMBINED_VERSION} characters")


def write_monsters(source, version, content=CONTENT, catalogue_page=CATALOGUE_PAGE):
    """Save monsters.json with the new version, then regenerate the CSV and
    the catalogue page from it."""
    check_version(version, content)
    source["balance_version"] = version
    for monster in source["monsters"]:
        if "balance_version" in monster:
            monster["balance_version"] = version
    (content / "monsters.json").write_text(json.dumps(source, indent=2, ensure_ascii=False) + "\n")
    csv_path = content / "monsters.csv"
    with open(csv_path, newline="") as handle:
        text = handle.read()
    with open(csv_path, "w", newline="") as handle:
        # Canonical CSV is LF-normalized for stable repository diffs.  The
        # renderer itself preserves caller-supplied line endings for isolated
        # transformation tests.
        handle.write(render_csv(text, source["monsters"]).replace("\r\n", "\n"))
    catalogue_page.write_text(render_catalogue_page(catalogue_page.read_text(), source["monsters"]))
