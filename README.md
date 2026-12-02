# nlo-animation-CFO
This is an animation lab for NLO-CFO

## What this is

A fire-button lab for the Catch Falling Objects (CFO) game. Each button plays one animation on real game art so it can be judged on its own. It is a design reference for the Flutter + Flame build, not a playable game.

Open `index.html` in a browser. It is one self-contained file. Live page: https://lance338.github.io/nlo-animation-CFO/

## What's in the lab

Design tabs above the stage switch the art. Every animation runs on every design.

| Tab | Art | Items | Hazards |
|---|---|---|---|
| W1 R3 P1 | W1R3P1 L6 | sun drops | bat |
| W1 R1 P1 | W1R1P1 L3 | feathers | owls |
| W2 R1 P1 | W2R1P1 | camp items | spiky hazard |
| W5 R1 P1 | W5R1P1 L3 | mushrooms | bugs |

- **While falling:** spawn flash and shadow, bubble for a special item, catch line, hazard idle (wing flap or rocking), hazard warning, hazard warning in both styles.
- **Item pickup:** today (reference), soak in, pop and praise, pop and praise with words.
- **Coins:** coin catch with counter bump, coin catch float up, coin catch line float up. Coins spin with a visible edge.
- **Hazard hit:** today (reference), bonk and bounce, spin out, bonk with a surprised bat (W1 R3 P1 only).
- **Power and finish:** star power (rainbow crystal), round complete.

The two "today" buttons are rebuilt from a screen capture of the current game, for comparison.

### Hazard warning and contrast

The warning has two styles. The lab checks the warning red against the play area of each background (WCAG 1.4.11, at least 3 : 1) and picks the style that passes. The table is in the developer panel for the hazard warning.

- **Glow:** red glow and ping ring. Passes on the light skies (W1 R1 P1, W2 R1 P1).
- **High contrast:** the same, with a white edge on the glow and ring and a small "!" badge so the cue does not rely on colour. Passes on every background. Needed on W1 R3 P1 (dusk sky) and W5 R1 P1 (dark forest).

## For the developer

Fire any animation, then open **For the developer** under the buttons. It lists each moment, how to build it in Flame, and the config values.

This handoff follows the app repo rules in `.ai/rules/`:

- **Where it lives.** Game type is `catch_falling_object`. Components are `*_component.dart` files in `lib/games/catch_falling_object/`. They read what they need through facade methods on the game and never touch `ref` or providers (`flame-games.md`).
- **Config.** Every number lives in one `CFG` object near the top of the script in `template.html`. The panel prints it in snake_case, the way it would sit in `game_specific.animation`, for a Freezed model in `lib/models/` (one model per file, `@JsonKey` names, `@Default` values).
- **Sizing.** Numbers are design units: Figma px on the 1194 x 834 game frame. Convert them to screen ratios the way `docs/flame-sizing-strategy.md` does for this game (x over 1194, y over 834). Never ship pixel values.
- **Motion.** Described as Flame effects (ScaleEffect, MoveEffect, MoveAlongPathEffect, OpacityEffect, RotateEffect, SequenceEffect). Timed steps are effects or timer components, never `Future.delayed`. Curves use Flutter's names (`easeOut`, `easeOutBack`, `elasticOut` and so on).
- **Lottie.** Bursts are Lottie one-shots: spawn at the event point, play once, remove at the end. Load them through `Flame.bundle` with no `assets/` prefix. Never use `rootBundle` or a plain asset loader: streamed assets are not in the app bundle and show blank on a device (`game-content-and-assets.md`). The `lottie/cfo/...` paths in the config are placeholders; where shared game effects live under `assets/` is your call.
- **Words.** Text the player sees (`banner_text`, `praise`) goes in `lib/l10n/app_en.arb`, not in the level JSON.
- **Colours.** Hex values in the config become named `VividColors` tokens. New ones this lab needs: hazard warning red `#CC1F0E`, warning keyline `#FFFFFF`, coin edge `#E39A00`, coin edge light `#FFDE6B`, coin edge dark `#A86400`.
- **Git.** Commits here use `type(scope): description` with no AI attribution.

### Things the lab fakes

- **Wing flap.** The lab folds strips of the flat hazard sprite. In the app, export the wings as their own layers (they are separate vectors in Figma) and rotate each about its shoulder.
- **Coin edge.** Drawn in code. In the app, two layers (face and edge) or an 8 frame sprite sheet.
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
python3 build.py            # template.html + art + lottie -> index.html
```

`template.html` is the source. `index.html` is generated. `art/templates.json` lists the design tabs: art files, item colours, hazard wing strips and the sampled play area colours used by the contrast check.
