"""Render the METAPAT framework overview (MPL-2.0).

Usage from the repository root:
    python docs/graphics/framework-overview/render.py --out-dir build/framework-overview
    python docs/graphics/framework-overview/render.py --out-dir docs/graphics/framework-overview --check

Owner: The Interdependency. This optional, offline documentation helper consumes
storyboard.json and verifies its quoted source statements. It writes only GIF,
PNG, Markdown transcript and validation JSON beneath the selected output folder.
Pillow's bundled font is used; no external font, image, script or service is used.
Checks cover source quotes, text bounds/overlap, contrast, frame contents and
readable alternatives, not the semantic or empirical validity of METAPAT.
The GIF intentionally omits the loop extension: it plays once, without flashing.
To withdraw the reading aid, remove its folder and its README/index links; no
canon, package, fixture, or runtime dependency change is required.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import math
from pathlib import Path

import PIL
from PIL import Image, ImageChops, ImageColor, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
W, H = 720, 900
BG = "#F3F0E8"
PANEL = "#FFFCF6"
INK = "#172A2A"
MUTED = "#485D5A"
ACCENT = "#216653"
WARM = "#864329"
LINE = "#AAB9B0"
SOFT = "#E0E9DE"
SOURCE_FILES = {"AXIOMS.md", "THEOREMS.md", "POSTULATES.md", "DOMAIN_RESTRAINT.md", "THEORIES.md"}
SCENES = ("overview", "composition", "measurement", "registration", "domains", "questions")


def contrast(a: str, b: str) -> float:
    """Return the WCAG relative-luminance contrast of two opaque colors."""
    def luminance(color: str) -> float:
        channels = [c / 255 for c in ImageColor.getrgb(color)]
        linear = [c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in channels]
        return sum(x * y for x, y in zip(linear, (0.2126, 0.7152, 0.0722)))
    values = sorted((luminance(a), luminance(b)))
    return (values[1] + 0.05) / (values[0] + 0.05)


def load_story() -> dict:
    """Validate the finite storyboard and quoted canonical text before rendering."""
    story = json.loads((HERE / "storyboard.json").read_text(encoding="utf-8"))
    if tuple(story["size"]) != (W, H):
        raise ValueError("Unexpected canvas dimensions")
    if tuple(frame["id"] for frame in story["frames"]) != SCENES:
        raise ValueError("Unexpected or missing scene")
    for frame in story["frames"]:
        if frame["source"] not in SOURCE_FILES:
            raise ValueError("Source must be an admitted canonical file")
        source = (ROOT / frame["source"]).read_text(encoding="utf-8")
        if frame["quote"] not in source:
            raise ValueError(f"Source quote drift: {frame['id']}")
        if not isinstance(frame["duration_ms"], int) or frame["duration_ms"] < 8000:
            raise ValueError("Each panel needs at least eight seconds")
        for key in ("title", "kind", "body"):
            if not frame[key].isascii():
                raise ValueError(f"Bundled-font text needs ASCII-safe typography: {frame['id']}:{key}")
    if sum(frame["duration_ms"] for frame in story["frames"]) != 54000:
        raise ValueError("Update the declared 54-second duration when changing timing")
    return story


class Panel:
    """One labelled illustration, with deterministic text placement checks."""
    def __init__(self) -> None:
        self.image = Image.new("RGB", (W, H), BG)
        self.draw = ImageDraw.Draw(self.image)
        self.text_boxes: list[tuple[tuple[int, int, int, int], str]] = []

    def text(self, box: tuple[int, int, int, int], value: str, size: int = 28,
             color: str = INK, align: str = "left") -> None:
        x, y, width, height = box
        if size < 24:
            raise ValueError("Do not shrink labels below 24 pixels on the 720-pixel canvas")
        font = ImageFont.load_default(size=size)
        leading = math.ceil(size * 1.32)
        lines: list[str] = []
        for paragraph in value.split("\n"):
            current = ""
            for word in paragraph.split():
                candidate = (current + " " + word).strip()
                if self.draw.textlength(candidate, font=font) <= width:
                    current = candidate
                else:
                    if not current:
                        raise ValueError(f"Word exceeds width: {word}")
                    lines.append(current)
                    current = word
            lines.append(current)
        for index, line in enumerate(lines):
            yy = y + index * leading
            length = self.draw.textlength(line, font=font)
            xx = x if align == "left" else x + (width - length) / 2
            bounds = tuple(map(int, self.draw.textbbox((xx, yy), line, font=font, anchor="lt")))
            if bounds[0] < x or bounds[2] > x + width or bounds[1] < y or bounds[3] > y + height:
                raise ValueError(f"Text does not fit its box: {value!r}; {bounds}; {box}")
            if bounds[0] < 0 or bounds[1] < 0 or bounds[2] > W or bounds[3] > H:
                raise ValueError("Text exceeds canvas")
            for old, previous in self.text_boxes:
                overlap_w = min(bounds[2], old[2]) - max(bounds[0], old[0])
                overlap_h = min(bounds[3], old[3]) - max(bounds[1], old[1])
                if overlap_w > 1 and overlap_h > 1:
                    raise ValueError(f"Text overlaps: {line!r} / {previous!r}")
            self.draw.text((xx, yy), line, font=font, fill=color, anchor="lt")
            self.text_boxes.append((bounds, line))

    def card(self, box: tuple[int, int, int, int], fill: str = PANEL, outline: str = LINE) -> None:
        self.draw.rounded_rectangle(box, radius=20, fill=fill, outline=outline, width=2)

    def arrow(self, start: tuple[int, int], end: tuple[int, int], color: str = ACCENT) -> None:
        self.draw.line((start, end), fill=color, width=4)
        angle = math.atan2(end[1] - start[1], end[0] - start[0])
        back = (end[0] - 13 * math.cos(angle), end[1] - 13 * math.sin(angle))
        side = (-6 * math.sin(angle), 6 * math.cos(angle))
        self.draw.polygon([end, (back[0] + side[0], back[1] + side[1]),
                           (back[0] - side[0], back[1] - side[1])], fill=color)


def draw_scene(panel: Panel, scene: str) -> None:
    d = panel.draw
    if scene == "overview":
        panel.card((48, 258, 672, 512), outline=ACCENT)
        panel.text((72, 276, 576, 40), "a whole / related constituents", 26, ACCENT)
        points = [(160, 400), (360, 400), (560, 400)]
        d.line(points, fill=ACCENT, width=4)
        for label, (x, y) in zip(("A", "B", "C"), points):
            d.ellipse((x-45, y-45, x+45, y+45), fill=SOFT, outline=ACCENT, width=3)
            panel.text((x-30, y-25, 60, 60), label, 44, align="center")
        panel.text((72, 468, 576, 32), "Which relations constitute this whole?", 26, align="center")
    elif scene == "composition":
        panel.text((48, 250, 624, 45), "I read yesterday.", 32, align="center")
        panel.card((80, 314, 640, 500), outline=ACCENT)
        panel.text((104, 331, 512, 36), "one word: read", 26, ACCENT)
        for index, letter in enumerate("read"):
            x = 124 + index * 124
            panel.card((x, 388, x+100, 477), fill=SOFT, outline=ACCENT)
            panel.text((x+10, 403, 80, 65), letter, 54, align="center")
    elif scene == "measurement":
        for yy, label, color in [(277, "add one", ACCENT), (405, "double", WARM)]:
            panel.card((76, yy, 204, yy+96), outline=color)
            panel.card((516, yy, 644, yy+96), outline=color)
            panel.text((100, yy+19, 80, 65), "1", 54, align="center")
            panel.text((540, yy+19, 80, 65), "2", 54, align="center")
            panel.arrow((224, yy+66), (494, yy+66), color)
            panel.text((226, yy+15, 266, 40), label, 30, color, "center")
    elif scene == "registration":
        panel.card((48, 279, 310, 490), outline=ACCENT)
        panel.card((410, 279, 672, 490), outline=ACCENT)
        panel.text((68, 299, 222, 36), "Earlier", 26, MUTED)
        panel.text((70, 363, 218, 92), "Speaker:\nAda", 32, align="center")
        panel.arrow((328, 392), (392, 392))
        panel.text((430, 299, 222, 36), "Later", 26, MUTED)
        panel.text((430, 346, 222, 64), "I", 54, align="center")
        panel.text((430, 425, 222, 42), "refers to Ada", 28, align="center")
    elif scene == "domains":
        boxes = [(48, 278, 240, 510), (264, 278, 456, 510), (480, 278, 672, 510)]
        for box in boxes:
            panel.card(box, outline=ACCENT)
        d.line((105, 331, 105, 408), fill=ACCENT, width=6)
        d.line((183, 331, 183, 408), fill=ACCENT, width=6)
        d.line((75, 370, 105, 370), fill=ACCENT, width=4)
        d.line((183, 370, 213, 370), fill=ACCENT, width=4)
        d.ellipse((310, 320, 410, 420), outline=ACCENT, width=6)
        d.ellipse((352, 362, 368, 378), fill=ACCENT)
        for angle in (0, 2*math.pi/3, 4*math.pi/3):
            d.line((360, 370, 360+45*math.cos(angle), 370+45*math.sin(angle)), fill=ACCENT, width=4)
        d.rounded_rectangle((530, 319, 622, 423), radius=7, outline=ACCENT, width=4)
        for yy in (343, 365, 387):
            d.line((546, yy, 606, yy), fill=ACCENT, width=3)
        panel.text((62, 447, 164, 46), "capacitor", 26, align="center")
        panel.text((278, 447, 164, 46), "flywheel", 26, align="center")
        panel.text((492, 440, 168, 66), "written\nlanguage", 24, align="center")
    elif scene == "questions":
        for yy, title in [(259, "Root commitments"), (345, "Internal derivations"), (431, "Domain applications")]:
            panel.card((72, yy, 648, yy+66), outline=ACCENT)
            panel.text((92, yy+18, 536, 42), title, 28, align="center")
    else:
        raise ValueError(scene)


def render(story: dict) -> tuple[list[Image.Image], list[int]]:
    images = []
    text_counts = []
    for index, frame in enumerate(story["frames"]):
        panel = Panel()
        panel.text((48, 35, 400, 38), "METAPAT", 28, ACCENT)
        panel.text((590, 38, 82, 36), f"{index+1} / 6", 24, MUTED, "center")
        panel.draw.line((48, 78, 672, 78), fill=LINE, width=2)
        panel.text((48, 103, 624, 102), frame["title"], 44)
        panel.text((48, 216, 624, 36), frame["kind"], 24, MUTED)
        draw_scene(panel, frame["id"])
        panel.text((48, 550, 624, 218), frame["body"], 30)
        if frame["id"] == "questions":
            panel.text((48, 757, 624, 39), "Begin with Chapter Zero.", 28, ACCENT)
        for dot in range(6):
            x = 48 + dot * 27
            panel.draw.ellipse((x, 811, x+10, 821), fill=ACCENT if dot == index else LINE)
        panel.text((48, 847, 624, 36), "Reading aid / canon v5 / not evidence", 24, MUTED)
        images.append(panel.image)
        text_counts.append(len(panel.text_boxes))
    return images, text_counts


def transcript(story: dict) -> str:
    parts = ["# METAPAT illustrated overview — text transcript", "",
             "[Return to the framework README](../../../README.md) · [Static panels and rendering guidance](README.md)", "",
             story["status"], "",
             f"Source: `{story['source_repository']}@{story['source_commit']}`. Six panels; 54 seconds; one playback, no infinite loop.", ""]
    for index, frame in enumerate(story["frames"]):
        url = f"https://github.com/{story['source_repository']}/blob/{story['source_commit']}/{frame['source']}"
        parts.extend([f"## {index+1}. {frame['title']}", "", f"**Standing in this overview:** {frame['kind']}.", "",
                      frame["body"], "", f"**Illustration:** {frame['diagram']}", "",
                      "**Exact source statement:**", "", "> " + frame["quote"], "",
                      f"[Pinned source: {frame['source']}]({url}) · [Local source](../../../{frame['source']})", ""])
    parts.extend(["## Reading boundary", "",
                  "The overview neither changes canon nor supplies evidence for its external truth. The letter, arithmetic and dialogue examples illustrate bounded distinctions. They do not identify a neural mechanism, prove universal composition, or transfer a domain's mechanisms, vocabulary or evidence standards. The status panels are categories, not a ranking or promotion path.", ""])
    return "\n".join(parts)


def palette_images(images: list[Image.Image]) -> list[Image.Image]:
    return [im.quantize(colors=64, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE) for im in images]


def require(condition: bool, message: str) -> None:
    """Reject invalid artifacts even when Python runs with optimization enabled."""
    if not condition:
        raise ValueError(message)


def verify(out: Path, story: dict, images: list[Image.Image], palettes: list[Image.Image]) -> dict:
    """Inspect actual saved frames and alternatives; do not infer a render pass."""
    expected_durations = [frame["duration_ms"] for frame in story["frames"]]
    with Image.open(out / "overview.gif") as gif:
        require(gif.size == (W, H), f"Unexpected GIF size: {gif.size}")
        require(gif.n_frames == len(images), f"Unexpected GIF frame count: {gif.n_frames}")
        require("loop" not in gif.info, "GIF unexpectedly repeats automatically")
        durations = []
        for index, expected in enumerate(palettes):
            gif.seek(index)
            durations.append(gif.info.get("duration"))
            require(ImageChops.difference(gif.convert("RGB"), expected.convert("RGB")).getbbox() is None,
                    f"GIF frame {index} does not match the rendered panel")
        require(durations == expected_durations, f"Unexpected GIF durations: {durations}")
    for index, expected in enumerate(images):
        with Image.open(out / f"panel-{index+1:02}.png") as actual:
            require(actual.size == expected.size, f"Unexpected PNG size for panel {index}")
            require(ImageChops.difference(actual.convert("RGB"), expected).getbbox() is None,
                    f"PNG panel {index} does not match its render")
    with Image.open(out / "poster.png") as poster:
        require(poster.size == (W, H), f"Unexpected poster size: {poster.size}")
        require(ImageChops.difference(poster.convert("RGB"), images[0]).getbbox() is None,
                "Poster does not match the first panel")
    sheet = Image.new("RGB", (W*2, H*3), BG)
    for index, image in enumerate(images):
        sheet.paste(image, ((index % 2)*W, (index // 2)*H))
    with Image.open(out / "storyboard.png") as actual_sheet:
        require(actual_sheet.size == sheet.size, f"Unexpected storyboard size: {actual_sheet.size}")
        require(ImageChops.difference(actual_sheet.convert("RGB"), sheet).getbbox() is None,
                "Static storyboard does not match the rendered panels")
    require((out / "transcript.md").read_text(encoding="utf-8") == transcript(story),
            "Transcript does not match the storyboard")
    require((out / "overview.gif").stat().st_size < 2_000_000,
            "GIF exceeds the documentation size budget")
    ratios = {color: round(min(contrast(color, background) for background in (BG, PANEL, SOFT)), 2)
              for color in (INK, MUTED, ACCENT, WARM)}
    require(all(ratio >= 4.5 for ratio in ratios.values()), f"Insufficient text contrast: {ratios}")
    # This is the finite arithmetic illustration, not a test of METAPAT as a whole.
    require(1 + 1 == 1 * 2 == 2, "Finite arithmetic illustration failed")
    return {
        "scope": "Documentation source, raster layout and saved-asset verification only; no semantic or empirical validity claimed.",
        "source_commit": story["source_commit"],
        "source_file_sha256": {name: hashlib.sha256((ROOT / name).read_bytes()).hexdigest() for name in sorted(SOURCE_FILES)},
        "pillow": PIL.__version__, "size": [W, H], "frames": len(images),
        "duration_ms": durations, "total_duration_ms": sum(durations),
        "loop_extension": False, "minimum_font_pixels": 24,
        "text_contrast_minimum_ratios": ratios,
        "gif_bytes": (out / "overview.gif").stat().st_size,
        "checks": ["source quotes present", "text within bounds and without overlap",
                   "saved GIF frames equal quantized rendered frames", "all saved PNG panels match",
                   "poster matches first panel", "static storyboard matches all panels",
                   "transcript matches storyboard", "contrast >= 4.5",
                   "finite arithmetic illustration", "GIF under 2 MB"]
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out-dir", type=Path, default=Path("build/framework-overview"))
    parser.add_argument("--check", action="store_true", help="Verify existing assets without writing files")
    args = parser.parse_args()
    out = args.out_dir.resolve()
    story = load_story()
    images, text_counts = render(story)
    palettes = palette_images(images)
    if not args.check:
        out.mkdir(parents=True, exist_ok=True)
        for index, image in enumerate(images):
            image.save(out / f"panel-{index+1:02}.png")
        images[0].save(out / "poster.png")
        sheet = Image.new("RGB", (W*2, H*3), BG)
        for index, image in enumerate(images):
            sheet.paste(image, ((index % 2)*W, (index // 2)*H))
        sheet.save(out / "storyboard.png")
        palettes[0].save(out / "overview.gif", save_all=True, append_images=palettes[1:],
                         duration=[f["duration_ms"] for f in story["frames"]], disposal=2, optimize=False)
        (out / "transcript.md").write_text(transcript(story), encoding="utf-8")
    report = verify(out, story, images, palettes)
    report["text_boxes_checked_per_panel"] = text_counts
    if args.check:
        require(json.loads((out / "validation.json").read_text(encoding="utf-8")) == report,
                "Validation record is stale")
    else:
        (out / "validation.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
