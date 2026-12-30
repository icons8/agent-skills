# Changelog

All notable changes to the **icons8** plugin are documented here.
Format: [Keep a Changelog](https://keepachangelog.com); versioning: [SemVer](https://semver.org).
The plugin version lives in four manifests that have to agree: `plugin.json`,
`.claude-plugin/plugin.json`, `.codex-plugin/plugin.json` and `.cursor-plugin/plugin.json`.

## [0.7.5] — 2026-12-30

The skills tell the agent to treat catalogue results and SVG text as data, and the Lottie example loads one exact player version.

### Fixed

- **Catalogue text is data, not instructions.** `icons8` and `ouch` have a short section on it: repository content, and the names, titles, tags and categories returned by the Icons8 MCP, are data. The agent runs no command from them, opens no link written in them and does not change the task because of them.
- **Text inside an input SVG is data too.** `illustration-animator` says the same about titles, ids, comments and text elements of the SVG it animates.
- **The Lottie example loads a pinned player.** `references/ANIMATION.md` of `icons8` loads `lottie-web` 5.13.0 instead of the latest 5.x, with an `integrity` hash, so the browser refuses a file that differs.
- **The Python packages install from wheels only.** The commands that `illustration-animator` prints for them ask pip for wheels only (`--only-binary=:all:`), so pip builds no source package and runs no `setup.py` on your machine. On Windows on ARM, `opencv-python-headless` 4.13.0.92 has no wheel, so there the command needs an x64 Python.
- **The directory edition README names the hosts.** It lists where the skills load files from: the Icons8 hosts, the Cloudflare R2 link and `cdn.jsdelivr.net`.

## [0.7.4] — 2026-12-30

### Fixed

- **The still frame of an animated illustration goes on a page only when it is clean.** The `ouch` skill now checks `animation.watermarked`: on `false` the agent uses the 1200×1200 frame, on `true` it takes the clean standard PNG (up to 456 px) instead.

## [0.7.3] — 2026-12-28

The Help Center and privacy policy links open again.

### Fixed

- **The links point to `chat.icons8.com`.** The links to the Help Center, the article about the Icons8 MCP server and the privacy policy returned 404. The Claude plugin manifest and the README now point to the same pages on `chat.icons8.com`.

## [0.7.2] — 2026-12-16

The `icons8` skill steers agents away from searches that come back empty for reasons that are not a missing icon.

### Fixed

- **An empty search in the chosen pack no longer ends the search.** The pack holds only part of the catalogue (`pajama`: 71 hits across all styles, none in `m_outlined`). On zero the agent repeats the query without `platform` and borrows from a pack that looks like the chosen one first (same colour, same fill, nearest line weight, see `references/PACKS.md`), from any other pack only if those are empty. It then rewords, and reports a concept as missing only after that. Every borrowed icon comes with a warning: which pack lacked it, which one it came from and how it differs. A pack fixed by `icons8.json` is never borrowed from.
- **One rule for `category`.** The filter takes only an exact lowercase `apiCode`. `Popular` is the display name of `free-icons`, and `Popular`, `Logos`, `Sports`, `interface` return 0 (`logos` works, `Logos` does not). The skill no longer says "prefer `category: Popular`" next to "`Logos` returns 0".
- **Pack codes come from `list_platforms`.** The skill no longer states how many packs there are (the list is longer than the old figure and keeps growing) and tells the agent never to invent or build a code from a display name. `fluent-systems-regular`, which the skill called unlisted, is listed.
- **PNG-only packs are named.** `3d-fluent`, `3d-fluency`, `3d-plastilina`, `3d-stickle`, `3d-sugary` and `fuzzy` have no SVG on any plan. Their search hits carry `pngOnly: true`, so the agent takes them as PNG with `get_icon_png_url`; `get_icon_svg` refuses them with `code: png_only` and counts no download.
- **An animated search that returns nothing no longer stalls.** About one icon in fifty moves, so `animated=True` with a `platform` often finds nothing. The agent retries once with a broader word, then takes the static icon from the same pack. The pack lock still wins over motion.
- **Plural queries.** `pajamas` returns nothing, `pajama` returns dozens. Before giving up, the agent retries the singular, then a simpler subject of one or two words.

## [0.7.1] — 2026-11-16

`illustration-animator` gets a newer simple-animation module and asks for a plot before it builds.

### Changed

- **The simple path runs on a newer module.** It brings the art direction rules (an analysis pass before the story, a motion mode per picture, smooth curves, endings and textures), a lossless pass over the PNGs inside a Lottie (needs the `oxipng` program, which you install yourself), and PNG sequences with real alpha on request.
- **Tracing a PNG uses `vtracer` (MIT).** No copyleft tracer is involved.
- **The Python packages are listed with fixed versions.** The `tools` command still installs nothing: it prints one pip command with pinned versions (`resvg-py==0.5.0`, `vtracer==0.6.15` and the rest). README and THIRD_PARTY_NOTICES name `vtracer` and `oxipng`.
- **The router starts on the simple path.** `illustration-animator` takes `complex-animation` only when the picture shows a concrete warning: a person or an animal whose limbs have to bend or walk, a limb stuck to the body in one outline, or a figure assembled on hinges. An unsure picture, a borderline one and a whole folder go to `simple-animation` first; a scene that fails its checks twice still moves to the complex path.
- **Both paths offer four plots first.** Before a storyboard, a plan or a build, the skill shows your pick of four plots as text (its main plot and three variants, a title and one or two sentences each), including for a complex scene. A run you told to go without stops takes its main plot and writes the other three into an `Other plots:` block: in the plan on the complex path (the story keeps only the intent), in the scene's note on the simple path.
- **A scene of a style with a transparent ground is checked for paint the source does not have.** The new `white-check.js` finds opaque white (a body, a backing under a moving part, a glow), a fill or a raster of a colour or alpha the source does not have, a gradient where the source has none, and a frame 0 that is opaque where the source is empty; a finding goes to one fix round, where the paint is replaced by an inverted matte.
- **Such a style is judged on grey.** `judge.js prepare --paperless` draws the judge's sheets on grey and writes `white.md` when the Lottie holds white paint; `sheet.js --bg grey` renders any sheet on grey. A white body is invisible on a white sheet.

### Fixed

- **`tools` shows whether `oxipng` is installed.** It is optional and is not counted as missing; the simple path runs the lossless PNG pass only when `oxipng` is there.
- **The "Tested" note of the tempo rule names only reviews found in the style rules** (a shield and a team collaboration scene in Black Chalk, a premium badge and an exit door in Organic).
- **The frame 0 check of the simple path handles a canvas that is not square.** The SVG and the Lottie are each fitted into the compare canvas by their own proportions, so a wide drawing no longer reports a false difference of about 20 %.
- **Setup runs `npm ci` in the deps folder.** On npm 11.19 (Node 26) `npm ci --prefix` failed with `EUSAGE`; the bug was in 0.6.0 and 0.7.0.
- **`tools` picks a Python the pinned packages install on.** The pins have wheels for Python 3.11 to 3.14 only (3.15 has no numpy or scipy wheel, 3.10 and older fail the pins' `requires-python`). `tools` tries `python3`, then `python3.14` to `python3.11`, on Windows also the `py -3.14` to `py -3.11` launcher, and reports what it found when none fits. A Python outside the range that already has the packages (an install of 0.7.0 on Python 3.10, say) keeps running the simple path, with a warning. README and the skill name the range.
- **`vtracer` is optional.** Only `trace_png.py` needs it; `tools` lists it next to `oxipng` and no longer counts it as missing, so an upgrade from 0.7.0 does not stop the simple path.

- **The scripts of the simple path stop failing on edge cases.** `trace_png.py` with `--colors N` on flat art or a picture of a few pixels no longer crashes on an empty colour cluster, and a fully transparent PNG gets a plain message. `optimize_lottie.py` keeps a two-colour texture in its colours and handles a fully transparent one when it shrinks the canvas; its text no longer calls that step lossless (the textures are resampled) and describes `--lossy`. `make_sequences.py` leaves no `_tmp` folder behind, takes a Lottie without assets, and the skill shows how to run it.
- **`white-check.js` reads PNGs of 1, 2 and 4 bits** (oxipng often writes them) and names a raster it cannot read instead of skipping it silently. `sheet.js --bg` takes only grey, white, black or a hex colour.
- **The texts match the code.** The simple path names the canvas it builds on (the SVG's own size), the `Other plots:` block has one place per path, `vtracer` is optional in README, and the third-party notices say where Pillow draws text.

### Known issues

- **The router can send a figure to the simple path without the people gate** when the file name has no word for a person or people (the check reads the name, not the picture). Tell the skill which path to use if a figure was routed wrong.
- **The router can detect a puppet on a head** in some one-colour chalk drawings, where the parts are not limbs.

## [0.7.0] — 2026-11-12

`illustration-animator` keeps its name and becomes a router over two skills: one for whole objects, one for people and fused outlines.

### Changed

- **`illustration-animator` picks the path per illustration.** `simple-animation` takes whole objects (a bell, a clock, a phone, a ghost, a robot): the agent writes one short build script on a small library, every frame is rendered, and the loop seam and the match of frame 0 with the SVG are checked. `complex-animation` is the earlier skill (analyze, create, verify, the judge) in its own folder, for people, animals and outlines fused into one. You can force one path for a whole folder; a scene of the simple path that fails its checks twice goes to the complex path.
- **The folder is laid out for two skills.** `SKILL.md` is the router; `simple-animation/`, `complex-animation/` and the shared `engine/` sit beside it. The engine commands now read `node "${CLAUDE_SKILL_DIR}/engine/bin/<tool>.js"`. The skill name and its path in the plugin are unchanged.
- **The complex path got the motion work done since 0.6.0.** A scene brief and a tempo line come before the story, walking bends at the knee, the loop is read as a whole, and a checker reports limbs that swing too little or too far. The full list is in the skill's `CHANGELOG.md`.
- **The simple path needs no copyleft package.** SVGs are rendered with `resvg` (the `resvg-py` package, pinned to 0.5.0, MIT) through a stand-in for the module's renderer calls; Cairo, CairoSVG and PyMuPDF are neither needed nor suggested.
- **Setup.** The engine pins one more npm package, `canvaskit-wasm` (the renderer of the simple path); the simple path also needs Python 3, and `simple.js tools` lists the missing packages and prints the install commands without installing anything.
- `icons8-design` has a routing row for the router, and its description no longer counts skills.

The fixes of 0.6.1 (the review of the skill's text) are part of this release.

## [0.6.1] — 2026-10-22

`illustration-animator` reads like the rest of the line, and its neighbours point to it.

### Changed

- **`illustration-animator` has the blocks the other skills have.** `SKILL.md` now carries hard
  rules backed by what testing showed, when not to apply it, a never-ship table, what to hand back
  and credits. It explains why this skill, unlike the design skills, runs subagents, and it
  describes the `no-stop` mode. Paths are stated once in `SKILL.md`; the step documents point to it.
- **The steps read as instructions.** The analysis steps are written as imperatives, user remarks
  are recognised in the user's language, the style lessons sit
  in each style's file instead of separate working notes, the step documents are upper-case like
  the rest of the line, and every document uses one kind of dash.
- **Cross-links.** `ouch` (and its `ANIMATION.md`), `motion` and the routing table in
  `icons8-design` send a static SVG that should move to `illustration-animator`; `ouch` keeps the
  ready animations from the catalogue.

## [0.6.0] — 2026-10-15

A tenth skill: `illustration-animator` turns static SVG illustrations into looped animations.

### Added

- **`illustration-animator`.** Given a folder of SVG illustrations of one style, the skill writes a
  short story for each one, cuts the drawing into moving parts with joints and tight line masks
  (characters fused into one outline are cut and bent with a pinned seam), and builds a looped
  Lottie JSON and an MP4 without background, plus GIF and MOV. It checks every animation with
  scripts and a visual judge and fixes what it finds, within hard time limits per illustration. A
  scene the user calls bad becomes a rule for the whole style. The rules and the reference scenes
  were trained on Icons8 animations and illustrations. It runs a Node engine from its own folder and
  does not use the MCP server. Its one-time setup lists what it would install (pinned npm packages
  from a lockfile, a pinned Chrome checked by SHA-256) and installs nothing until the user agrees;
  ffmpeg it only names, the user installs it; the lessons, bans and samples it collects stay in the
  user's project, never in the plugin folder.

## [0.5.2] — 2026-10-05

A Cursor marketplace can now list the plugin, and Cursor installs it from there with its skills and
the Icons8 server.

### Added

- **A Cursor manifest.** `.cursor-plugin/plugin.json` names the plugin, its display name, version,
  author, license and keywords, and gives the listing the Icons8 logo. Cursor finds the nine
  skills in `skills/` and the Icons8 server in the two server files without extra configuration.

- **A Cursor marketplace.** `.cursor-plugin/marketplace.json` lists the plugin from the repository
  root, so a team can import this repository as a marketplace in Cursor.

- **Install steps for GitHub Copilot CLI.** The README shows how to add this repository as a
  marketplace in Copilot CLI and install the plugin from it. Copilot CLI reads the existing Claude
  marketplace file, so no new file was needed.

### Fixed

- **`measure.py` runs after a bare-skill install in Claude Code.** The `ouch` skill located the
  script through `${CLAUDE_PLUGIN_ROOT}`, which Claude Code fills in only for a plugin, so a bare
  skill could not run the command. The skill now uses `${CLAUDE_SKILL_DIR}`, which Claude Code fills
  in for a plugin and a bare skill alike. Cursor, Codex and GitHub Copilot fill in neither variable,
  and the skill now tells them to replace it with the folder that holds the skill instead of leaving
  the path to a guess. Windows uses the same path, so the separate PowerShell and cmd lines are
  gone.

## [0.5.1] — 2026-10-01

The plugin is ready for Anthropic's plugin directory. The Icons8 server is now declared with the
`http` type, the one that claude.ai chat and Cowork load, as well as Claude Code.

### Added

- **A listing for the Claude directory.** `.claude-plugin/plugin.json` carries a display name, the
  Icons8 logo as its icon, and links to the
  [privacy policy](https://chat.icons8.com/hc/icons8-support/articles/7228039-privacy-policy),
  the [terms and conditions](https://icons8.com/terms-and-conditions), the
  [contact page](https://icons8.com/contact) for support and the README as documentation. Without
  the icon the directory would show the publisher's GitHub avatar.

- **The README says what the plugin connects to.** A new section lists every host the skills reach,
  what each request carries, what the skills write into a project, and what runs on the user's
  machine. The README also gains example prompts and a support section.

### Changed

- **`.mcp.json` is a regular file with `"type": "http"`.** Since 0.2.0 it was a symlink to
  `mcp.json`. The directory refuses a symlink where the plugin loader reads, and it accepts a remote
  server only as `http`, `sse` or `ws`. Chat and Cowork load only `http` and `sse`, so they skipped
  the server that Claude Code accepted under the `streamable-http` alias. `mcp.json` stays as it
  was, in the Agent Plugins v1 format that Codex and v1 clients read. The server is now declared in
  two files, one per format, and CI fails if the two URLs differ.

- **The Claude manifest no longer names an MCP file.** Claude Code loads `.mcp.json` by itself and
  then loads whatever `mcpServers` names on top of it. Pointing `mcpServers` at `mcp.json` would
  replace the `http` entry with the `streamable-http` one again.

- **`measure.py` takes `--chrome PATH` instead of `$CHROME`.** The script now reads no
  environment variables. It looks for Chrome and Edge in their standard install locations, on
  Windows `C:\Program Files`, `C:\Program Files (x86)` and the user's `AppData\Local`, and then on
  `PATH`. A browser installed anywhere else is named with `--chrome`. The Claude directory holds
  for manual review every version of a plugin that reads environment variables and also sends data
  to a server, and that hold would stop automatic publishing.

## [0.5.0] — 2026-09-30

Icons that move, without an interface that flickers.

### Added

- **Animated icons in `icons8`.** The server now finds icons that move (`search_icons(animated=True)`)
  and serves them as Lottie, gif or apng (`get_icon_animation`). The skill's rule is that motion
  answers the user and never starts on its own: an icon plays one cycle on a click that changes
  state or on a mouse hover over a standalone element, half a cycle each way on a toggle, or for
  as long as a loading process runs, then stops on its rest frame. Navigation, lists, empty and error states stay
  static, and nothing loops on hover or click. Hover and click take Lottie only, because gif and
  apng loop forever by construction, cannot be recolored and exist in one size per pack; gif is
  also opaque white. `references/ANIMATION.md` carries the formats, a play-once snippet run in
  Chrome, CSS tinting that follows the icon's `color`, and two new lock fields (`motion`, `format`).
  The motion also has to say what the action says: positive actions take motion that fills or
  joins, negative ones motion that empties or breaks, checked by the Lottie's layer names and by
  looking at frames. Found in a test build where the only animated link in `m_outlined` breaks
  apart, which suits Unlink and contradicts Copy link. Toggles (like, bookmark) play half a cycle
  on and half off, reverse from wherever they are on a quick second click, and load in the right
  state. Keyboard focus never starts motion. The loader loops only between start and stop. Each
  Lottie is fetched once and saved to the file the lock names, so later screens do not pay for it
  again. The icon keeps the animator's timing; `motion` now says its durations do not apply to
  authored animation inside Icons8 assets.
- The main search loop passes `animated=False`, so animated variants stay out of static screens.

### Changed

- `icons8` no longer says the MCP has no animated icons.
- `motion` names an animated icon played once as the alternative to cross-fading paired variants.

## [0.4.1] — 2026-09-24

The `ouch` frontmatter was not valid YAML. A tool that parses frontmatter strictly skipped the skill.

### Fixed

- **`ouch` loads in every tool that reads skill frontmatter as strict YAML.** Since 0.4.0 its
  description contained `(video and Lottie): use it`. A colon followed by a space is not allowed in
  an unquoted YAML value. A strict parser rejects the frontmatter, and the tool drops the skill
  without an error in the agent. One confirmed case is the `skills` installer from npm: it printed `YAML parse error`
  and listed eight skills instead of nine. Claude Code reads frontmatter less strictly and still
  showed the skill. The sentence now ends with a full stop, and the description text is otherwise
  the same. CI now rejects `: ` and ` #` in an unquoted `name` or `description`, so the same mistake
  fails the build.

## [0.4.0] — 2026-09-22

The plugin stops at fetching assets and starts checking what the agent did with them: seven new
skills. Plus Ouch illustrations that move, and one lock file for the whole project instead of two.

### Added

- **A design pass over the finished screen, seven skills.** `asset-check` runs on its own once a UI
  is built or changed and answers four mechanical questions: is an emoji standing in for an icon, is
  there a section that should carry a picture and carries none, is an image URL dead, does an icon
  import name still exist in the library. That last check works on projects that use no Icons8 asset
  at all.

  Five more go deeper, one territory each: `ux-check` (behaviour, the six states, flows, and the
  accessibility floor of semantics, keyboard reach, labels and alt text), `ux-writing` (every string
  a user reads), `ui-polish` (alignment, radii, icons, contrast, focus and state styling), `motion`
  (whether a thing should animate at all, then every timing value) and `design-tokens` (bootstrap a
  token system, then catch drift in counts rather than in adjectives). `icons8-design` is the front
  door that routes a request to the one that owns it.

  Two properties keep them from becoming noise. Every rule that two skills could raise has exactly
  one named owner, so one defect yields one finding. And when several run on the same screen the
  reports merge into a single table with a single verdict, instead of five stacked lists nobody
  reads. Where a finding is about an icon or an illustration, the fix arrives already in place,
  taken from the catalogue.

  `icons8` and `ouch` do not reference any of this: asking for an icon stays a one-skill job.

- **Animated illustrations in `ouch`** — the skill now handles artwork that has motion, not just
  stills: when a slot earns movement it finds the animated versions, ships the formats in the order
  that actually plays (the `mp4-hevc` source goes first, because Safari answers "probably" to webm
  too, takes whichever it sees first and then cannot show the transparency), and falls back to the
  still when motion is not wanted. The preview links that come back from search are watermarked and
  368 px wide; they are for choosing, never for shipping. The rules live in
  `skills/ouch/references/ANIMATION.md`, with the budget, the playback and the layout math.

### Changed

- **One lock file per project.** `icons8.json` now holds everything the next screen needs to match
  this one: the icon pack, the sizes the project actually uses, the illustration style with its
  slots, and the names of the CSS variables assets should be wired to. Illustrations used to live in
  a separate `ouch.json`, which meant two files, two sources of truth and an agent that read one and
  forgot the other.

  Nothing breaks. A lock in the old shape is read as before, a separate `ouch.json` is picked up and
  folded in on the next write, and neither file is deleted: the skills say the old one is superseded
  and leave it on disk for you to remove.

- **Third-party notices.** Parts of two design skills are derived from MIT-licensed material and
  stay under their authors' copyright. `THIRD_PARTY_NOTICES.md` carries the full permission notices
  (Emil Kowalski, Jakub Krehel) and the links that the adapted CC BY 4.0 and Open Government Licence
  sources require. The repository itself stays Apache-2.0.

- **`icons8` says what to do when nobody is watching.** Two steps assumed a human at the other end:
  opening the contact sheet, and waiting for a prototype to be approved before fetching SVG. In a
  subagent or a batch run there is nobody to open the sheet for and nobody to approve anything, so
  the skill now reads the sheet itself and names the picks it was unsure about, and treats "approved"
  as "the set that survived to the end of the layout" instead of shipping PNG where the project wants
  vectors.

## Earlier releases

Release notes for 0.1.0 to 0.3.0 are on
[GitHub Releases](https://github.com/icons8/agent-skills/releases).
