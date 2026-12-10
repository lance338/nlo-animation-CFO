# nlo-animation-CFO
Neelo Animation Labs: fire-button labs for the Neelo game types, one per game.

Live page: https://lance338.github.io/nlo-animation-CFO/

## What's here

The top page (`index.html`) is a launch pad with one tile per game.

| Folder | Lab | Live |
|---|---|---|
| `cfo/` | Catch Falling Objects | https://lance338.github.io/nlo-animation-CFO/cfo/ |
| `runner/` | Runner | https://lance338.github.io/nlo-animation-CFO/runner/ |
| (soon) | Hasee Bounce | Coming soon |

Each lab has its own README, `template.html`, `art/`, `lottie/`, `sounds/` and `build.py`. Each `index.html` is one self-contained file.

## Build

Run `npm install` once at the top (for `lottie-web`). Then run `python3 build.py` inside a lab's folder to rebuild its `index.html`.

The launch pad thumbnails are in `launch/`.
