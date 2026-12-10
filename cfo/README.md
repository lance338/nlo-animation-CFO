# nlo-animation-CFO
This is an animation lab for NLO-CFO

## What this is

A fire-button lab for the Catch Falling Objects (CFO) game. Each button plays one animation on real game art so it can be judged on its own. It is a design reference for the Flutter + Flame build, not a playable game.

Open `index.html` in a browser. It is one self-contained file. Live page: https://lance338.github.io/nlo-animation-CFO/cfo/

## What's in the lab

Design tabs above the stage switch the art. Every animation runs on every design.

| Tab | Art | Items | Hazards |
|---|---|---|---|
| W1 R3 P1 | W1R3P1 L6 | sun drops | bat |
| W1 R1 P1 | W1R1P1 L3 | feathers | owls |
| W2 R1 P1 | W2R1P1 | camp items | spiky hazard |
| W5 R1 P1 | W5R1P1 L3 | mushrooms | bugs |

- **While falling:** spawn flash and shadow, bubble for a special item, catch line, hazard idle (wing flap or rocking), and four hazard warnings: red glow, shape glow, double ping and siren.
- **Item pickup:** today (reference), soak in (one gold colour for every item), twinkle pop, twinkle pop with words. The words are a list of strings, so the same popup can show +1, +2, +3 by changing them.
- **Coins:** coin catch float up, coin catch line float up. Coins spin with a visible edge.
- **Hazard hit:** today (reference), bonk and bounce, spin out, bonk with a surprised bat (W1 R3 P1 only).
- **Power and finish:** star power (rainbow crystal), round complete.

The two "today" buttons are rebuilt from a screen capture of the current game, for comparison.

### Sound Lab

The Sound Lab tab is the only place sounds are chosen. Nothing about sound lives in `CFG`. Each moment (item catch, coin catch, hazard hit, bubble pop, star power on, star power ending, hazard pops, round complete, Nova cheer) has a list of options. Tap one to hear it and use it. Picks are kept in the browser, and "Copy picks" gives the chosen file for each moment.

The options come from two places: the Neelo Sound Library (`lance338/nlo-sound-library`) and the takes picked in the drag and drop Sound Lab (`lance338/dnd-neelo`). The files are in `sounds/`, listed in `sounds/sounds.json`.

- Game code calls `sfx('catch')` and so on. In the app that is the `audioService` facade on the game, never a component with `ref`. Audio paths include the `assets/` prefix.
- A streak plays the same file one step higher on each catch ("Rising notes on a streak").
- Files in `sounds/` are normalized by `build_sounds.py`: one fixed gain toward -16.5 LUFS, then a peak limiter at -1.8 dBTP, no compression, MP3 44.1 kHz mono 128 kbps. The measured level of each file is in `sounds/sounds.json` and shown in the Sound Lab. A few short, peaky hits land below -16.5 because they reach the peak ceiling first.
- The "today" buttons and the hazard warnings are silent.

### Hazard warning and contrast

There are four hazard warnings, all in the same soft red (`#FF2D55`), and none of them scale the hazard. Red glow is a glow and ping ring. Shape glow follows the outline of the hazard. Double ping has two rings that chase each other outward. Siren has two beams that sweep round. Each of the last three plays next to the red glow for comparison. The developer panel for the hazard warning shows a contrast check of that red against the play area of each background (WCAG 1.4.11, at least 3 : 1). This red is under 3 : 1 on all four backgrounds: about 2.3 and 2.2 on the light skies (W1 R1 P1, W2 R1 P1), 1.4 on W1 R3 P1 (dusk sky) and 1.0 on W5 R1 P1 (dark forest). The larger size, the pulse and the ping ring carry the warning.

## For the developer

Fire any animation, then open **For the developer** under the buttons. It lists each moment, how to build it in Flame, and the config values.

This handoff follows the app repo rules in `.ai/rules/`:

- **Where it lives.** Game type is `catch_falling_object`. Components are `*_component.dart` files in `lib/games/catch_falling_object/`. They read what they need through facade methods on the game and never touch `ref` or providers (`flame-games.md`).
- **Config.** Every number lives in one `CFG` object near the top of the script in `template.html`. The panel prints it in snake_case, the way it would sit in `game_specific.animation`, for a Freezed model in `lib/models/` (one model per file, `@JsonKey` names, `@Default` values).
- **Sizing.** Numbers are design units: Figma px on the 1194 x 834 game frame. Convert them to screen ratios the way `docs/flame-sizing-strategy.md` does for this game (x over 1194, y over 834). Never ship pixel values.
- **Motion.** Described as Flame effects (ScaleEffect, MoveEffect, MoveAlongPathEffect, OpacityEffect, RotateEffect, SequenceEffect). Timed steps are effects or timer components, never `Future.delayed`. Curves use Flutter's names (`easeOut`, `easeOutBack`, `elasticOut` and so on).
- **Lottie.** Bursts are Lottie one-shots: spawn at the event point, play once, remove at the end. Load them through `Flame.bundle` with no `assets/` prefix. Never use `rootBundle` or a plain asset loader: streamed assets are not in the app bundle and show blank on a device (`game-content-and-assets.md`). The `lottie/cfo/...` paths in the config are placeholders; where shared game effects live under `assets/` is your call.
- **Words.** Text the player sees (`banner_text`, `praise`) goes in `lib/l10n/app_en.arb`, not in the level JSON.
- **Colours.** Hex values in the config become named `VividColors` tokens. New ones this lab needs: hazard warning red `#FF2D55`, coin edge `#E8A200`, coin edge highlight `#FFD75A`.
- **Git.** Commits here use `type(scope): description` with no AI attribution.

### Things the lab fakes

- **Wing flap.** The lab folds strips of the flat hazard sprite. In the app, export the wings as their own layers (they are separate vectors in Figma) and rotate each about its shoulder.
- **Coin edge.** Drawn in code as one flat colour with a soft highlight band near side profile. In the app, two layers (face and edge) or an 8 frame sprite sheet.
- **Crystal.** Drawn in code. `art/crystal.svg` is a still of the shape. It needs final art.
- **Surprised bat face** and **coin counter** are drawn in code and need real art.

### Lottie files (`lottie/`)

All are 60 fps, shape layers only, transparent background.

| File | Used for |
|---|---|
| `cfo_pop_twinkle.json` | Catch effect on items and coins |
| `cfo_soak_ripple.json` | Soak in |
| `cfo_spawn_rays.json` | Spawn flash |
| `cfo_bubble_pop.json` | Bubble pop |
| `cfo_bonk.json` | Hazard hit impact |
| `cfo_pickup_pop.json` | Star power flash and hazard pop |
| `cfo_finish_rays.json` | Round complete |
| `cfo_dust.json`, `cfo_feather_puff.json`, `cfo_slot_ping.json`, `cfo_pop_halo.json`, `cfo_pop_bloom.json`, `cfo_pop_rise.json` | Not used by the current lab; earlier options kept for reference |

`cfo_soak_ripple.json`, `cfo_spawn_rays.json` and `cfo_slot_ping.json` use a magenta placeholder (`#FF00FF` and `#FF80FF`) that the lab swaps for the item colour at runtime.

## Rebuilding

```
npm install                 # lottie-web, inlined into the page
python3 build_lottie.py     # writes lottie/*.json
python3 build_sounds.py     # only to refresh sounds/ from the two source repos
python3 build.py            # template.html + art + lottie + sounds -> index.html
```

`template.html` is the source. `index.html` is generated. `art/templates.json` lists the design tabs: art files, item colours, hazard wing strips and the sampled play area colours used by the contrast check.
