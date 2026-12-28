# METAPAT — illustrated framework overview

[Return to the framework](../../../README.md) · [Watch the GIF](overview.gif) · [Text transcript](transcript.md)

**Standing:** an editorial reading aid to canon v5. It is not new doctrine,
a proof, a measurement, an experiment, or validation of a domain application.

The six-panel overview lasts 54 seconds. It plays once, without an infinite loop,
rapid transitions, or flashing. The main README uses a static poster linked to
the GIF so that opening the text does not start motion. A GIF has no universal
pause or reduced-motion control; use the static panels or transcript if you
want to control the pace. No information is available only in the animation.

[![A static overview poster introduces questions about wholes, relations, change, and observation. Open the linked GIF for the six-panel sequence, or continue to the static storyboard below.](poster.png)](overview.gif)

## Static storyboard

The complete illustration is also available as [one static image](storyboard.png).
These individual panels remain readable without animation:

### 1. Structure and change

![A labelled whole surrounds three labelled constituents and their connections. The illustration asks which relations constitute the whole; it does not make geometry the definition of every relation.](panel-01.png)

### 2. One word. Related parts.

![Four ordered letter tiles spell read inside a word boundary, beneath the sentence I read yesterday. A whole can participate while its constituents and order remain present. This is an illustration, not proof of universal composition.](panel-02.png)

### 3. A reading is not an action.

![Two rows start at 1 and end at 2. One is labelled add one and the other double. Identical observed endpoints do not uniquely identify the action.](panel-03.png)

### 4. History can change registration.

![An illustrative dialogue retains the earlier identification Speaker: Ada when a later I appears. It illustrates a question about retained context, not a measured psychological result.](panel-04.png)

### 5. Compare. Do not collapse.

![Separate cards show a capacitor, a flywheel, and written language. They can illustrate retained state without sharing one physical mechanism or transferring domain evidence.](panel-05.png)

### 6. Questions before answers.

![Three equal, unconnected cards identify root commitments, internal derivations, and domain applications. They are kinds of claim, not a confidence ranking or promotion ladder. Unresolved questions remain hmmm.](panel-06.png)

## Source and scope

The [storyboard](storyboard.json) binds this overview to
`The-Interdependency/metapat@548420b2e9f0b3df4dacd99b65390b1c6910f7c0`.
The [transcript](transcript.md) gives every caption, diagram description, an exact
source quotation, and links to both the pinned source and the local canon.

The renderer verifies the presence of those quotations before drawing. This
checks quotation fidelity, not equivalence of every paraphrase or correctness
of the framework. The illustrations summarize the pinned METAPAT sources;
they do not introduce new canonical geometry or other doctrine.

The source files retain authority over this companion. If they change, review
the storyboard and its claims before regenerating; do not silently update its
source revision or turn an unresolved claim into a result.

## Rebuild and inspect

This optional documentation tool uses Pillow and its bundled scalable font.
There are no remote fonts, images, scripts, APIs, or rendering services. Its
dependency does not change METAPAT's runtime or development dependencies.

From the repository root, in an environment with the optional dependency:

```bash
python -m pip install -r docs/graphics/framework-overview/requirements.txt
python docs/graphics/framework-overview/render.py --out-dir build/framework-overview
python docs/graphics/framework-overview/render.py --out-dir build/framework-overview --check
python docs/graphics/framework-overview/check_renderer.py
```

To regenerate the committed documentation assets, explicitly choose this
folder as `--out-dir`. The renderer overwrites only its named output files in
the selected directory. It does not edit canon, source modules, package data,
fixtures, or the storyboard.

Generated files: `overview.gif`, `poster.png`, six `panel-*.png` images,
`storyboard.png`, `transcript.md`, and `validation.json`.

The checks inspect actual saved GIF frames, dimensions, durations, lack of a loop
extension, static panels, poster, transcript, text bounds/overlap, foreground
contrast, file-size budget, and the finite arithmetic illustration. Inspect the
actual panels as well: these checks are not a substitute for visual or semantic
review. The source quotes and image dimensions are not empirical measurements
of METAPAT's validity.

The optional `check_renderer.py` regression check creates temporary outputs and
checks both normal and optimized (`python -O`) execution. Valid artifacts must
pass; changed PNG pixels, a looping GIF, a mismatched transcript, and a stale
validation record must fail. The renderer uses explicit guards so optimization
does not disable verification. This is documentation-tool coverage, not a
restoration of the removed runtime test suite.

The authoring dependency is pinned to Pillow 13.0.0. Rasterization can vary with
font-engine/platform builds; universal byte-identical image reproduction is not
claimed. A differing rebuild needs inspection rather than a fabricated pass.

### Dependency advisory

Pillow 13.0.0 is affected by
[GHSA-rr9w-vmjp-9cg9](https://github.com/advisories/GHSA-rr9w-vmjp-9cg9), an
`ImageMath` integer-arithmetic availability issue. At publication review, the
advisory reported no released patched version. The new requirements file is an
additional pin to an affected version; the pre-existing graphics helper's pin
does not make this dependency unaffected.

This renderer does not import or invoke `ImageMath`, evaluate image-math
expressions, or accept remote image input. It draws RGB panels and checks its
local generated outputs. A source-level exposure review found no path to this
advisory's vulnerable operation in the helper. That scoped finding is not a
security certification of Pillow and does not close the advisory. Update both
graphics requirements when a suitable fixed release is available; reassess
exposure if image inputs or processing operations change.

## Remaining boundary

Human understanding and agreement with the framework are not established by
rendering. No neural mechanism, universal composition claim, physical theory,
or domain transfer was tested by this overview. The open questions and evidence
limits in the [claims ledger](../../claims-ledger.md) remain unchanged.
