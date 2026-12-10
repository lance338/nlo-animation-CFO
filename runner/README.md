# nlo-animation-runner
An animation lab for the NLO Runner game.

## What this is

A fire-button lab for the Runner game, built the same way as the CFO lab. Each button plays one animation on real game art so it can be judged on its own. It is a design reference for the Flutter + Flame build, not a playable game.

Open `index.html` in a browser. It is one self-contained file.

## What's in the lab

Design tabs above the stage switch the art. Every animation runs on every design.

| Tab | Art | Items | Obstacles |
|---|---|---|---|
| W5 R2 P1 | W5R2P1 L3 | fireflies | 4 |
| W3 R3 P1 | W3R3P1 L1 | shells | 5 |
| W2 R2 P1 | W2R2P1 L1 | orbs | 6 |

- **Item glow:** the light beam is gone. A soft still halo sits behind each item and two tiny sparkles pop at its edge on a slow beat. Items float and keep their shadow on the road.
- **Item collect:** word pop, float up.
- **Obstacle hit:** bonk, dizzy stars and the slow down from the prototype. The obstacle does not fly off; it squishes with a flash and its own sound, then dims.
- **Round finish:** right after the player collects the final item, the finish fires: crouch, burst, confetti and banner. The run eases to a stop.
- **Animated background (experiment):** in W2 a sun peeks between the peaks with slow soft beams, and the clouds drift. In W5 the waterfall streaks slide gently down and soft fireflies glow in the forest. In W3 the fish swim left to right and loop, and the seaweed sways. The checkbox under the stage keeps it on for every animation.

Everything spawns at the horizon, where the road meets the sky, and comes down its lane. Depth uses the projection from the runner prototype (`lance338/runnergamechanges`, `flame_depth.dart`), fitted to the road painted in the background.


### Sound Lab

The only place sounds are chosen: item catch, hazard hit, obstacle reacts, round complete. Picks are kept in the browser. Files are the CFO lab set, at -16.5 LUFS, true peak -1.8 dB, MP3 44.1 kHz mono 128 kbps.

## For the developer

Every animation has a "For the developer" panel with the moments, how to build each in Flame, and the config keys in snake_case.

## Build

`python3 build.py` embeds `art/`, `lottie/` and `sounds/` into `template.html` and writes `index.html`. Needs `npm install` for `lottie-web`.
