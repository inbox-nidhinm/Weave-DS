#!/usr/bin/env python3
"""Checks Weave and writes every file that is made from another.

    python3 tools/build.py

The JSON files are the source: tokens/*.tokens.json, components/*/NAME.json,
icons/icons.json and cursors/cursors.json. Change those by hand. This writes
tokens/tokens.css, tokens/pictures and every README.md but the first, and
stops with a list if anything is out of step: a token, picture, page or icon
that is named but not here, one that is here but not named, a choice with no
value. It needs Python 3 and nothing else.
"""

import itertools
import json
import pathlib
import re
import sys
import xml.dom.minidom

REPO = pathlib.Path(__file__).resolve().parent.parent
TOKENS, COMPONENTS = REPO / "tokens", REPO / "components"
MADE = "<!-- Made by tools/build.py from {}. Change that, not this. -->\n\n"
ROLES = "surface|ink|fill|border|control|effect|overlay|size|width|height|line|radius|space|opacity|duration|delay|easing|font|type|text|shadow|palette"
NAMED = re.compile(rf"(?<![\w/.`(-])((?:{ROLES})/[a-z0-9]+(?:[-/][a-z0-9]+)*)")
faults = []


def read(path):
    try:
        return json.loads(path.read_text())
    except (OSError, ValueError) as why:
        sys.exit(f"{path.relative_to(REPO)}: {why}")


def write(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text.rstrip() + "\n")


# Tokens


def flatten(tree, kind=None, path=()):
    """Every token in a file, as {name: (kind, value, what it is for)}."""
    kind = tree.get("$type", kind)
    if "$value" in tree:
        return {"/".join(path): (kind, tree["$value"], tree.get("$description", ""))}
    found = {}
    for key, branch in tree.items():
        if not key.startswith("$"):
            found.update(flatten(branch, kind, path + (key,)))
    return found


def load(name):
    return flatten(read(TOKENS / f"{name}.tokens.json"))


light, dark = load("colour.light"), load("colour.dark")
plain = {}
for file in ("palette", "size", "radius", "space", "opacity", "motion", "type", "shadow"):
    plain.update(load(file))
tokens = {**light, **plain}
if list(light) != list(dark):
    faults.append(f"tokens: light and dark do not name the same colours: {sorted(set(light) ^ set(dark))}")


def aliases(value):
    if isinstance(value, str):
        return re.findall(r"\{([^}]+)\}", value)
    if isinstance(value, dict):
        value = list(value.values())
    return [a for v in value for a in aliases(v)] if isinstance(value, list) else []


for name, (kind, value, _) in tokens.items():
    if not kind:
        faults.append(f"tokens: {name} has no $type")
    for alias in aliases(value):
        if alias.replace(".", "/") not in tokens:
            faults.append(f"tokens: {name} points at {alias}, which is not a token")


def var(name):
    return "--" + name.replace("/", "-")


def css(kind, value):
    if isinstance(value, str) and value.startswith("{"):
        return f"var({var(value[1:-1].replace('.', '/'))})"
    if kind == "color":
        alpha = value.get("alpha", 1)
        if alpha == 1:
            return value["hex"]
        rgb = [int(value["hex"][i:i + 2], 16) for i in (1, 3, 5)]
        return f"rgb({rgb[0]} {rgb[1]} {rgb[2]} / {round(alpha * 100)}%)"
    if kind in ("dimension", "duration"):
        return f"{value['value']}{value['unit']}"
    if kind == "cubicBezier":
        return f"cubic-bezier({', '.join(f'{n:g}' for n in value)})"
    if kind == "fontFamily":
        return ", ".join(f if f in ("serif", "sans-serif") or f.startswith("-") else f'"{f}"' for f in value)
    if kind == "typography":
        part = {k: css(None, v) if isinstance(v, str) else v for k, v in value.items()}
        return f"{part['fontWeight']} {part['fontSize']}/{part['lineHeight']} {part['fontFamily']}"
    if kind == "shadow":
        layers = value if isinstance(value, list) else [value]
        return ", ".join(" ".join(css("dimension", s[k]) for k in ("offsetX", "offsetY", "blur", "spread")) + " " + css(None, s["color"]) for s in layers)
    return f"{value:g}" if isinstance(value, (int, float)) else str(value)


def lines(group, indent):
    return "\n".join(f"{indent}{var(n)}: {css(k, v)};" for n, (k, v, _) in group.items())


# Shadows name colours that change with the mode, so they are set again where the colours are.
shadows = {n: t for n, t in plain.items() if n.startswith("shadow/")}
rest = {n: t for n, t in plain.items() if n not in shadows}
faces = "\n".join(
    f'@font-face {{ font-family: "{family}"; font-weight: {weight}; src: url("../fonts/{file}"); font-display: swap; }}'
    for family, weight, file in (("AA Bridge Slab", 300, "AABridgeSlab.ttf"), ("Inter", 400, "Inter-Regular.ttf"), ("Inter", 500, "Inter-Medium.ttf"), ("Inter", 600, "Inter-SemiBold.ttf"))
)
write(TOKENS / "tokens.css", f"""/* Made by tools/build.py from the .tokens.json files. Change those, not this.
   It follows the device. Set data-theme="light" or "dark" on any element to hold one there. */

{faces}

:root {{
{lines(rest, '  ')}
}}

:root, [data-theme="light"] {{
  color-scheme: light;
{lines({**light, **shadows}, '  ')}
}}

@media (prefers-color-scheme: dark) {{
  :root:not([data-theme="light"]) {{
    color-scheme: dark;
{lines({**dark, **shadows}, '    ')}
  }}
}}

[data-theme="dark"] {{
  color-scheme: dark;
{lines({**dark, **shadows}, '  ')}
}}
""")


# Pictures drawn from the tokens


def colour(name, mode):
    value = mode.get(name, plain.get(name))[1]
    while isinstance(value, str):
        value = mode[value[1:-1].replace(".", "/")][1]
    return value


def paint(value):
    return f'fill="{value["hex"]}" fill-opacity="{value.get("alpha", 1)}"'


def words(value):
    alpha = value.get("alpha", 1)
    return value["hex"].upper() + ("" if alpha == 1 else f" at {round(alpha * 100)}%")


def svg(width, height, inside):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">{inside}</svg>'


def swatch(name):
    halves = ""
    for x, mode in ((0, light), (32, dark)):
        ground = colour("surface/ground", mode)
        halves += f'<rect x="{x}" width="32" height="24" {paint(ground)}/><rect x="{x}" width="32" height="24" {paint(colour(name, mode))}/>'
    return svg(64, 24, f'<clipPath id="c"><rect width="64" height="24" rx="6"/></clipPath><g clip-path="url(#c)">{halves}</g><rect x=".5" y=".5" width="63" height="23" rx="5.5" fill="none" stroke="#808080" stroke-opacity=".35"/>')


pictures = {f"{n.replace('/', '-')}.svg": swatch(n) for n in light}
for name in plain:
    if name.startswith("palette/"):
        pictures[f"{name.replace('/', '-')}.svg"] = svg(32, 24, f'<rect width="32" height="24" rx="6" {paint(plain[name][1])}/>')
    if name.startswith("easing/"):
        a, b, c, d = (n * 64 for n in plain[name][1])
        pictures[f"{name.replace('/', '-')}.svg"] = svg(80, 80, f'<path d="M8 8V72H72" fill="none" stroke="#808080" stroke-opacity=".4"/><path d="M8 72C{8 + a:g} {72 - b:g} {8 + c:g} {72 - d:g} 72 8" fill="none" stroke="#788c15" stroke-width="2" stroke-linecap="round"/>')
sheet, blurs = "", ""
for row, mode in enumerate((light, dark)):
    sheet += f'<rect y="{row * 140}" width="640" height="140" {paint(colour("surface/ground", mode))}/>'
    for column, (name, (_, value, _)) in enumerate(shadows.items()):
        x, y = 40 + column * 150, row * 140 + 30
        for layer in value if isinstance(value, list) else [value]:
            tint, grow = colour(layer["color"][1:-1].replace(".", "/"), mode), layer["spread"]["value"]
            blur = layer["blur"]["value"] / 2
            blurs += f'<filter id="b{len(re.findall("<filter", blurs))}" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="{blur:g}"/></filter>'
            sheet += f'<rect x="{x - grow}" y="{y - grow + layer["offsetY"]["value"]}" width="{110 + 2 * grow}" height="{70 + 2 * grow}" rx="{12 + grow}" {paint(tint)} filter="url(#b{len(re.findall("<filter", blurs)) - 1})"/>'
        sheet += f'<rect x="{x}" y="{y}" width="110" height="70" rx="12" {paint(colour("surface/elevated", mode))}/>'
pictures["shadows.svg"] = svg(640, 280, blurs + sheet)
folder = TOKENS / "pictures"
folder.mkdir(exist_ok=True)
for old in folder.glob("*.svg"):
    if old.name not in pictures:
        old.unlink()
for file, text in pictures.items():
    write(folder / file, text)


# Words


def mark(text, where):
    """Sets token names in code letters, and faults one that is not a token."""
    def one(found):
        if found[1] not in tokens and found[1] not in shorthand:
            faults.append(f"{where}: names {found[1]}, which is not a token")
        return f"`{found[1]}`"
    return NAMED.sub(one, text)


shorthand = {"type/size", "type/line"}


def table(head, rows):
    # A page squeezes a picture in a column with no heading, so those columns have one as wide as it.
    cells = [[str(c).replace("|", "\\|").replace("\n", " ") for c in row] for row in rows]
    return "\n".join("| " + " | ".join(row) + " |" for row in [head, ["---"] * len(head), *cells])


def bullets(items, where):
    return "\n".join(f"- {mark(item, where)}" for item in items)


def tree(rows):
    """A list of [depth, name] drawn as a tree."""
    out, open_ = [], []
    for i, (depth, name) in enumerate(rows):
        if depth == 0:
            out.append(name)
            open_ = []
            continue
        last = next((d <= depth and d != depth for d, _ in rows[i + 1:] if d <= depth), True)
        open_ = open_[:depth - 1] + [not last]
        out.append("".join("│  " if on else "   " for on in open_[:-1]) + ("└─ " if last else "├─ ") + name)
    return "```text\n" + "\n".join(out) + "\n```"


# Tokens page

GROUPS = (("surface", "Surfaces", "What things sit on."), ("ink", "Ink", "Words, icons and lines."), ("fill", "Fills", "Hover, selection and the filled controls."), ("border", "Lines", "Edges and rules."), ("control", "Controls", "Small fixed colours."), ("effect", "Shadows", "The colours of the shadows, and how strong each is."), ("overlay", "Overlay", ""))
page = [MADE.format("the .tokens.json files here") + """# Tokens

Every colour, size, letter size and timing in Weave has a name. The components name these. The few plain numbers in them, such as an icon’s size, are in points.

## Reading the files

Each `.tokens.json` file follows the Design Tokens Community Group’s format, which most tools can read. You need no tool to read it. A token is an entry with a `$value`, and often a `$description` that says what it is for:

```json
"surface": {
  "$type": "color",
  "ground": {
    "$value": { "colorSpace": "srgb", "components": [0.9686, 0.9686, 0.949], "hex": "#f7f7f2" },
    "$description": "The window and the page."
  }
}
```

`$type` says what kind of value a whole group holds. A value in curly brackets, such as `{ink.accent}`, means the same as that token.

One name is written three ways:

| Where | Written |
| --- | --- |
| In words, and in the components | `surface/ground` |
| Inside the token files | `{surface.ground}` |
| In CSS | `var(--surface-ground)` |

Colours are in two files, [light](colour.light.tokens.json) and [dark](colour.dark.tokens.json), with the same names in both. Everything else has one value for both.

Sizes are in points. On the web, one point is one CSS pixel, which is why the files say `px`.

[`tokens.css`](tokens.css) holds all of it for a web page. It follows the device’s light or dark, and `data-theme="light"` or `data-theme="dark"` on any element holds one there.

## Colours

Each swatch shows light, then dark, over the window’s own colour."""]
for group, title, about in GROUPS:
    rows = [[f"![](pictures/{n.replace('/', '-')}.svg)", f"`{n}`", mark(d, n), *(f"as `{m[n][1][1:-1].replace('.', '/')}`" if isinstance(m[n][1], str) else words(m[n][1]) for m in (light, dark))] for n, (_, _, d) in light.items() if n.startswith(group + "/")]
    page.append(f"### {title}\n\n{about}\n\n" + table(["Light,&nbsp;dark", "Token", "For", "Light", "Dark"], rows))
known = {n.split("/")[0] for n in light} - {g for g, _, _ in GROUPS}
if known:
    faults.append(f"tokens: no place on the page for {sorted(known)}")


def simple(title, about, prefixes, shape=lambda k, v: css(k, v).removesuffix("px")):
    rows = [[f"`{n}`", shape(k, v), mark(d, n)] for n, (k, v, d) in plain.items() if n.split("/")[0] in prefixes]
    head = ["Token", "Value", "For"]
    if not any(r[2] for r in rows):
        head, rows = head[:2], [r[:2] for r in rows]
    page.append(f"## {title}\n\n{about}\n\n" + table(head, rows))


simple("Opacity", "Two strengths for a whole control: held down, and not to be used.", ["opacity"], lambda k, v: f"{round(v * 100)}%")
styles = []
for name, (_, value, about) in plain.items():
    if name.startswith("text/"):
        size = value["fontSize"][1:-1].replace(".", "/")
        face = "AA Bridge Slab" if "display" in value["fontFamily"] else "SF Pro or Inter"
        role, step = name.split("/")[1:]
        letter, _, weight = step.partition("-")
        styles.append([f"`{name}`", f"{role} {letter} {weight}".title().strip(), face, plain[value["fontWeight"][1:-1].replace(".", "/")][1], css("dimension", plain[size][1])[:-2], css("dimension", plain[size.replace("/size/", "/line/")][1])[:-2], about])
page.append("""## Type

Two faces, five roles, three sizes of each. AA Bridge Slab is for display. The interface is SF Pro where the device has it, as every Mac does, and Inter everywhere else. AA Bridge Slab and Inter are in [`fonts/`](../fonts/README.md). SF Pro is Apple’s and cannot be passed on, so it is not here.

![The type scale](pictures/type.png)

- Display: the one great title of a page, or a big number.
- Headline: titles of pages, sections and large surfaces.
- Title: the name of the thing in view.
- Body: running words. Strong is for emphasis inside them.
- Label: controls, rows and small print, on one line. Regular for a label, Medium for what is current, Strong for a heading or a filled button.
- Label Key: outside the scale, 9 on 12, for the text on a [Key cap](../components/key-cap/README.md) and nothing else.

Line heights are fixed numbers, so a layout keeps its height in either face. Letter spacing is always 0.

""" + table(["Token", "In words", "Face", "Weight", "Size", "Line height", "For"], styles))
simple("Space", "Gaps and paddings.", ["space"])
simple("Radius", "How round corners are.", ["radius"])
simple("Sizes", "Heights, widths and line weights.", ["size", "width", "height", "line"])
page.append("## Shadows\n\nFour shadows, on light and on dark.\n\n![The four shadows](pictures/shadows.svg)\n\n" + table(["Token", "Across, down, blur, spread", "Colour", "For"], [[f"`{n}`", "<br>".join(", ".join(f"{s[k]['value']:g}" for k in ("offsetX", "offsetY", "blur", "spread")) for s in (v if isinstance(v, list) else [v])), f"`{(v if isinstance(v, list) else [v])[0]['color'][1:-1].replace('.', '/')}`", d] for n, (_, v, d) in shadows.items()]))
simple("Motion", "How long things take.", ["duration", "delay"], lambda k, v: f"{v['value']} ms")
page.append("The curve a change follows, time across and progress up:\n\n" + table(["Time&nbsp;across", "Token", "Curve", "For"], [[f"![](pictures/{n.replace('/', '-')}.svg)", f"`{n}`", ", ".join(f"{x:g}" for x in v), d] for n, (_, v, d) in plain.items() if n.startswith("easing/")]))
tones = [n.split("/")[2] for n in plain if n.startswith("palette/olive/")]
page.append("## Palette\n\nThe tones the colours are chosen from, for charts and pictures. Components never use these: they use the colours above. Each runs from 100, the darkest, to 0, near white, evenly in lightness. Each colour sits unchanged at 60, the grey at 100.\n\n" + table(["Token", *tones], [[f"`palette/{hue}/…`", *(f"![](pictures/palette-{hue}-{t}.svg)<br>{plain[f'palette/{hue}/{t}'][1]['hex'].upper()}" for t in tones)] for hue in dict.fromkeys(n.split("/")[1] for n in plain if n.startswith("palette/"))]))
write(TOKENS / "README.md", "\n\n".join(page))
if not (folder / "type.png").exists():
    faults.append("tokens/pictures/type.png is missing")


# Icons and cursors


def artwork(kind, source, about, columns):
    data, folder = read(REPO / kind / source), REPO / kind
    out, seen = [MADE.format(source) + about], set()
    for group in data["groups"]:
        rows = []
        for item in group[kind]:
            seen.add(item["name"] + ".svg")
            rows.append([f"![](%s.svg)" % item["name"], f"`{item['name']}`", *columns(item)])
        head = ["Icon" if kind == "icons" else "Cursor", "Name", "For"] + (["Hot spot"] if kind == "cursors" else [])
        out.append(f"## {group['name']}\n\n" + (group["about"] + "\n\n" if "about" in group else "") + table(head, rows))
    files = {p.name for p in folder.glob("*.svg")}
    for name in sorted(files ^ seen):
        faults.append(f"{kind}/{name}: " + ("is not in " + source if name in files else "is missing"))
    for name in files:
        try:
            xml.dom.minidom.parse(str(folder / name))
        except Exception as why:
            faults.append(f"{kind}/{name}: {why}")
    write(folder / "README.md", "\n\n".join(out))
    return {name[:-4] for name in files}


icons = artwork("icons", "icons.json", """# Icons

Drawn in a 16 box with a 1.3 line, round at its ends and corners. At another size the line keeps its share of the box.

An icon takes the colour of the words beside it, or `ink/secondary` at rest. The files hold that colour, #72726E: in code, put your own in place of it, or `currentColor`.

They come from Hugeicons, the free set, under the MIT licence in [`LICENSE.txt`](LICENSE.txt).""", lambda i: [i["use"]])
cursors = artwork("cursors", "cursors.json", """# Cursors

Drawn 32 by 32, black with a white outline, so they read on any ground. The hot spot is where a press lands, across and down from the top left.

In CSS: `cursor: url("arrow.svg") 11.5 11.5, default;`""", lambda c: [c["use"], ", ".join(f"{n:g}" for n in c["hot spot"])])


# Components


def joined(items):
    return items[0] if len(items) == 1 else ", ".join(items[:-1]) + " or " + items[-1]


def when(rule, choices):
    """{"Kind": ["A", "B"]} in words, leaving out a choice when every one of its options counts."""
    said = []
    for option, values in rule.items():
        every = choices[option]
        rest = [v for v in every if v not in values]
        if not rest:
            continue
        said.append(f"{option} " + (f"not {joined(rest)}" if len(every) > 3 and len(rest) == 1 else joined(values)))
    return ", ".join(said) or "Always"


def check_cases(cases, choices, shown, where):
    """Each choice of the options these cases name has one value, and only one, wherever the layer shows."""
    for case in cases + [{"when": rule} for rule in shown]:
        for option, values in case["when"].items():
            for value in values:
                if value not in choices.get(option, []):
                    faults.append(f"{where}: {option} has no {value}")
                    return
    options = [o for o in choices if any(o in case["when"] for case in cases) or any(o in rule for rule in shown)]

    def fits(rule, chosen):
        return all(chosen[option] in values for option, values in rule.items())

    for combo in itertools.product(*(choices[o] for o in options)):
        chosen = dict(zip(options, combo))
        if shown and not any(fits(rule, chosen) for rule in shown):
            continue
        met = sum(fits(case["when"], chosen) for case in cases)
        if met != 1:
            faults.append(f"{where}: {'no value' if not met else 'two values'} for {', '.join(f'{o} {v}' for o, v in chosen.items())}")


def show(value, where, owner=""):
    if isinstance(value, dict):
        return f"The {owner}’s own {value['same as']}"
    text = f"{value:g}" if isinstance(value, float) else str(value)
    return mark(text, where)


def part_page(part, everything, own, where, link):
    choices = {o["name"]: o["values"] for o in part["options"] if "values" in o}
    names = {o["name"] for o in part["options"]}
    for option in part["options"]:
        if "values" in option and option["default"] not in option["values"]:
            faults.append(f"{where}: {option['name']} starts at {option['default']}, which it does not have")
        if option["kind"] == "icon" and option.get("default") and option["default"] not in icons:
            faults.append(f"{where}: no icon {option['default']}")
    out = []
    for layer in part["layers"]:
        at = f"{where}, {layer['name']}"
        said = []
        if "shown when" in layer:
            said.append("Shown when " + ", or when ".join(when(r, choices) for r in layer["shown when"]) + ".")
        for key, words_ in (("turned on by", "Turned on by {}."), ("words from", "Its words are {}."), ("icon from", "{} chooses the icon.")):
            if key in layer:
                if layer[key] not in names:
                    faults.append(f"{at}: {layer[key]} is not an option")
                said.append(words_.format(f"*{layer[key]}*"))
        rows, held = [], layer.get("holds")
        if held:
            if held not in everything:
                faults.append(f"{at}: holds {held}, which is not a component")
            said.append(f"A {link(held)}." if held[0] not in "AEIOU" else f"An {link(held)}.")
        for key, value in [(f"its {k}", v) for k, v in layer.get("set to", {}).items()] + list(layer["values"].items()):
            if held and key.startswith("its ") and key[4:] not in everything.get(held, {}):
                faults.append(f"{at}: {held} has no {key[4:]}")
            key = key[0].upper() + key[1:]
            if isinstance(value, list):
                check_cases(value, choices, layer.get("shown when", []), f"{at}, {key}")
                for i, case in enumerate(value):
                    rows.append(["" if i else key, when(case["when"], choices), show(case["value"], at)])
            else:
                if key == "Icon" and value not in icons:
                    faults.append(f"{at}: no icon {value}")
                rows.append([key, "", show(value, at, part["name"])])
            for one in value if isinstance(value, list) else []:
                if key == "Icon" and one["value"] not in icons:
                    faults.append(f"{at}: no icon {one['value']}")
        out.append(f"#### {layer['name']}\n\n" + (" ".join(said) + "\n\n" if said else "") + table(["", "When", "Value"], rows))
    return "\n\n".join(out)


def anatomy_page(anatomy, where, level):
    return "\n\n".join([f"{level} Anatomy", anatomy["scale"], f"![Anatomy]({anatomy['picture']})", bullets(anatomy["notes"], where), "What is inside what:", tree(anatomy["layers"])])


def options_page(part):
    rows = [[o["name"], {"choice": ", ".join(o.get("values", [])), "words": "Any words", "on or off": "On, off", "icon": "Any [icon](../../icons/README.md)", "place": "Anything"}[o["kind"]], o.get("default", "").capitalize() if o["kind"] == "on or off" else o.get("default", ""), o["what"]] for o in part["options"]]
    return table(["Option", "Can be", "Starts as", "What it does"], rows)


sources = {p.parent.name: read(p) for p in sorted(COMPONENTS.glob("*/*.json"))}
for path in COMPONENTS.iterdir():
    if path.is_dir() and not (path / f"{path.name}.json").exists():
        faults.append(f"components/{path.name}: no {path.name}.json")
everything = {part["name"]: {o["name"]: o for o in part["options"]} for c in sources.values() for part in c.get("parts", [])}
home = {part["name"]: folder for folder, c in sources.items() for part in c.get("parts", [])}

for folder_name, c in sources.items():
    where, used = f"components/{folder_name}", set()

    def link(name, here=folder_name):
        return name if home.get(name) == here else f"[{name}](../{home.get(name, '')}/README.md)"

    parts = c.get("parts", [])
    out = [MADE.format(f"{folder_name}.json") + f"# {c['name']}\n\n{mark(c['summary'], where)}"]
    first = c.get("pictures", [])[:1] if c.get("anatomy") is None else [p for p in c["pictures"] if p["file"] in ("options.png", "dialog-in-place.png", "sizes.png")][:1]
    for picture in first:
        out.append(f"![{picture['title']}]({picture['file']})")
        used.add(picture["file"])
    out.append("## When to use it\n\n" + bullets(c["use"], where))
    out.append("## When to use something else\n\n" + bullets(c["instead"], where))
    if "anatomy" in c:
        out.append(anatomy_page(c["anatomy"], where, "##"))
        used.add(c["anatomy"]["picture"])
    if parts and any(p["options"] for p in parts):
        out.append("## Options" + "".join(f"\n\n### {p['name']}\n\n{options_page(p)}" if len(parts) > 1 else f"\n\n{options_page(p)}" for p in parts if p["options"]))
    out.append("## How it looks and behaves\n\n" + bullets(c["details"], where))
    if "behaviour" in c:
        for row in c["behaviour"]:
            if row["pointer"] not in cursors:
                faults.append(f"{where}: no cursor {row['pointer']}")
        out.append("## What each press, drag and key does\n\n" + table(["When", "What happens", "Pointer"], [[r["when"], mark(r["what"], where), f"![{r['pointer']}](../../cursors/{r['pointer']}.svg)<br>{r['pointer']}"] for r in c["behaviour"]]))
    for section in c.get("sections", []):
        out += [f"## {section['name']}\n\n{section['summary']}", anatomy_page(section["anatomy"], where, "###"), "### The forms\n\n" + table(["Form", "What it shows"], [[f["name"], f["shows"]] for f in section["forms"]]), f"![{section['name']}]({section['picture']})"]
        used |= {section["anatomy"]["picture"], section["picture"]}
    left = [p for p in c.get("pictures", []) if p not in first]
    if left:
        out.append("## Pictures\n\nEvery one is drawn at twice the size: open it to see it closer.\n\n" + "\n\n".join(f"### {p['title']}\n\n" + (p["note"] + "\n\n" if "note" in p else "") + f"![{p['title']}]({p['file']})" for p in left))
        used |= {p["file"] for p in left}
    if parts:
        out.append("## Every value\n\nEach part, from the outside in, with what it is made of. [Reading the values](../README.md#reading-the-values) explains the words." + (f" {c['resizes']}" if "resizes" in c else "") + "".join(f"\n\n### {p['name']}\n\n{part_page(p, everything, folder_name, where, link)}" for p in parts))
    write(COMPONENTS / folder_name / "README.md", "\n\n".join(out))
    here = {p.name for p in (COMPONENTS / folder_name).glob("*.png")}
    for name in sorted(here ^ used):
        faults.append(f"{where}/{name}: " + ("no page shows it" if name in here else "is missing"))

index = [MADE.format("the .json file in each folder") + "# Components\n\nEach folder holds one component: a `README.md` to read, a `.json` file with the same facts for a program, and its pictures, in light and in dark."]
for group in ("Buttons", "Toolbars", "Chips", "Fields", "Selection controls", "Surfaces", "Status and messages", "Data", "Patterns"):
    index.append(f"## {group}\n\n" + table(["Component", "For"], [[f"[{c['name']}]({f}/README.md)", c["summary"]] for f, c in sources.items() if c["group"] == group]))
if stray := {c["group"] for c in sources.values()} - set(re.findall(r"^## (.+)$", "\n".join(index), re.M)):
    faults.append(f"components: no place on the page for {stray}")
index.append("""## Not made yet

Weave is still being made. There are no tabs, no drawer, and no passing message that leaves by itself.

## Reading the values

Each component’s page ends with every value it is made of, one part at a time, and its `.json` file holds the same.

| Word | Means |
| --- | --- |
| `space/8`, `ink/primary` and the like | A [token](../tokens/README.md) |
| A plain number | Points |
| Width or height: hug | As big as what is inside |
| Width or height: fill | As big as the room it is in |
| Layout: row, column, grid | How the things inside are set out |
| Gap | The room between them. For a grid, down and then across |
| Padding | The room between the edge and what is inside. One number is every side; two are above and below, then the sides; four are top, right, bottom, left |
| Align | Where the things inside stand, across and then down |
| Fill: a + b | b is laid over a |
| Line | The colour of its outline. Line width four at a time is top, right, bottom, left |
| Line sits: inside | The line takes no room of its own: it is drawn within the edge |
| Radius | How round the corners are. Four at a time are top left, top right, bottom right, bottom left |
| Placed: left -3 | Laid over its parent, not in the row or column. A minus stands outside the parent’s edge |
| Moves | How long it takes from one place to the next, and the curve it follows |
| Clips | What reaches past the edge is cut off |
| Box | The square an icon stands in the middle of, and that is pressed |
| Too long | What happens to words that do not fit |
| When | The options it is true for. Empty is always |

A focus ring placed at -3 with a 1 point line inside it stands 2 clear of the control.""")
write(COMPONENTS / "README.md", "\n\n".join(index))


# Dependencies: which components are built from which. A part holds another in a layer ("holds"), or in its open place ("contains").


def linked(names):
    said = []
    for name in sorted(names):
        page = f"../components/{home[name]}/README.md"
        spot = "" if sources[home[name]]["name"] == name else "#" + name.lower().replace(" ", "-")
        said.append(f"[{name}]({page}{spot})")
    return ", ".join(said)


built = {}
for folder_name, c in sources.items():
    for part in c.get("parts", []):
        built[part["name"]] = {layer["holds"] for layer in part["layers"] if "holds" in layer} | set(part.get("contains", []))
        for name in built[part["name"]] - set(everything):
            faults.append(f"components/{folder_name}, {part['name']}: contains {name}, which is not a component")
            built[part["name"]].discard(name)
used_in = {name: {n for n, held in built.items() if name in held} for name in built}


def reached(name):
    found, left = set(), [name]
    while left:
        for one in used_in[left.pop()] - found:
            found.add(one)
            left.append(one)
    return found


alone = [n for n in built if not built[n] and not used_in[n]]
rows = [[linked([n]), linked(built[n]), linked(used_in[n]), linked(reached(n) - used_in[n])] for n in sorted(built) if n not in alone]
write(REPO / "dependencies" / "README.md", "\n\n".join([MADE.format("the .json file of each component") + """# Dependencies

Which components are built from which others. A change to one reaches everything built from it.

![Which components are built from which others](dependencies.png)

The picture is taken now and then, so it can be a little behind. The links below are made from the components themselves and are always up to date. A name in the picture with no link below has no page here yet. Icons are in the picture only: they are all on [their own page](../icons/README.md).""", "## What each is built from, and what it reaches", table(["Component", "Built from", "Used in", "And through those"], rows), "## On their own", "Built from no other component, and used in none: " + linked(alone) + "."]))
if not (REPO / "dependencies" / "dependencies.png").exists():
    faults.append("dependencies/dependencies.png is missing")


# Every link leads somewhere, and the version is the same everywhere

for path in REPO.rglob("*.md"):
    for name in re.findall(r"var\((--[\w-]+)\)", path.read_text()):
        if name not in map(var, tokens):
            faults.append(f"{path.relative_to(REPO)}: {name} is not in tokens.css")
    text = re.sub(r"```.*?```|`[^`\n]*`", "", path.read_text(), flags=re.S)
    for target in re.findall(r"\]\(([^)]+)\)", text):
        file, _, spot = target.partition("#")
        goal = (path.parent / file).resolve() if file else path
        if not goal.exists() or REPO not in (goal, *goal.parents):
            faults.append(f"{path.relative_to(REPO)}: {target} leads nowhere")
        elif spot and spot not in {re.sub(r"[^\w -]", "", h.lower()).strip().replace(" ", "-") for h in re.findall(r"^#+ (.+)$", goal.read_text(), re.M)}:
            faults.append(f"{path.relative_to(REPO)}: {target} has no such heading")
version = (REPO / "VERSION").read_text().strip() if (REPO / "VERSION").exists() else ""
newest = re.search(r"^## (\S+)", (REPO / "CHANGELOG.md").read_text() if (REPO / "CHANGELOG.md").exists() else "", re.M)
if not version or not newest or newest[1] != version:
    faults.append("VERSION and the newest entry in CHANGELOG.md differ")

if faults:
    print("\n".join(dict.fromkeys(faults)))
    sys.exit(f"\n{len(set(faults))} to put right.")
print(f"Weave {version}: {len(tokens)} tokens, {len(sources)} components, {len(icons)} icons, {len(cursors)} cursors. All in step.")
