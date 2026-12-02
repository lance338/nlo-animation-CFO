# nlo-animation-CFO
This is an animation lab for NLO-CFO

## What this is

A fire-button lab for the Catch Falling Objects (CFO) game. Each button plays one animation on the real W1R3P1 L6 art so it can be judged on its own. It is a design reference for the Flutter + Flame build, not a playable game.

Open `index.html` in a browser. It is one self-contained file.

## What's in the lab

- **While falling:** spawn flash and shadow, bubble for a special item, catch line, bat warning, bat warning with blink.
- **Sun drop pickup:** today (reference), soak in, pop and praise, pop and praise with words.
- **Coins:** coin catch with counter bump, coin catch float up, coin catch line float up.
- **Bat hit:** today (reference), bonk and bounce, spin out, bonk with a surprised bat.
- **Power and finish:** star power, round complete.

The two "today" buttons are rebuilt from a screen capture of the current game, for comparison.

## For the developer

- Fire any animation, then open **For the developer** under the buttons. It lists each moment, how to build it in Flame, and the config values.
- Every number lives in one `CFG` object near the top of the script in `template.html`. Keys are written the way they would sit in `game_specific.animation`.
- Distances are design units: Figma px on the 1194 x 834 game frame. Scale by board size.
- Curves use Flutter's names (`easeOut`, `easeOutBack`, `elasticOut` and so on).
- Motion is described as Flame effects (ScaleEffect, MoveEffect, MoveAlongPathEffect, OpacityEffect, SequenceEffect). Bursts are Lottie one-shots: spawn at the event point, play once, remove at the end.

### Lottie files (`lottie/`)

All are 60 fps, shape layers only, transparent background.

| File | Used for |
|---|---|
| `cfo_pop_twinkle.json` | Catch effect on sun drops and coins |
| `cfo_soak_ripple.json` | Soak in |
| `cfo_spawn_rays.json` | Spawn flash |
| `cfo_bubble_pop.json` | Bubble pop |
| `cfo_bonk.json` | Bat hit impact |
| `cfo_pickup_pop.json` | Star power pickup flash and bat pop |
| `cfo_finish_rays.json` | Round complete |
| `cfo_dust.json`, `cfo_feather_puff.json`, `cfo_slot_ping.json`, `cfo_pop_halo.json`, `cfo_pop_bloom.json`, `cfo_pop_rise.json` | Not used by the current lab; earlier options kept for reference |

`cfo_soak_ripple.json`, `cfo_spawn_rays.json` and `cfo_slot_ping.json` use a magenta placeholder (`#FF00FF` and `#FF80FF`) that the lab swaps for the item colour at runtime.

Mock-ups that need real art before they ship: the surprised bat face is drawn over the bat in code, and the coin counter is drawn in code.

## Rebuilding

```
npm install                 # lottie-web, inlined into the page
python3 build_lottie.py     # writes lottie/*.json
python3 build.py            # template.html + art + lottie -> index.html
```

`template.html` is the source. `index.html` is generated.
