# Wizard Platformer

Wizard C — a 16-bit style side-scrolling platformer in the spirit of Mega Man.
Single-file HTML5 canvas game: open `index.html` in a browser and play.

## The game
- **Hero:** Wizard C — kid wizard in a dark purple hooded cloak, wand in his **right hand in every pose** (idle, run, jump, shoot). Hard design lock.
- **Stage 1 — Twilight Ruins:** defeat the **Stone Shield Golem** (shield on his **right arm**; shoot the orange chest core when his fist slam exposes it — 19 core hits). Winning grants the **Shield spell**.
- **Stage 2 — The Sunken Vault:** built around the Shield (block charger boars to stagger them and open their gates).
- **Floating Lantern** (Stage 1 floater): stone golem lantern sprite drawn natively at game resolution (40x48, `tools/draw_lantern.py` regenerates the PNG), shoots a yellow flame projectile.

## Controls
- Move: Arrow keys / A,D · Jump: Space / W · Magic Missile: J / X
- Shield (Stage 2, hold): K / L · Confirm: Enter · Pause: P
- Touch pads appear on mobile; tap the screen to start.

## Art rule
Sprites are made **at the game's own resolution** in a 16-bit palette — never
downscaled from large renders (detail dies below ~48px; learned the hard way).

## Status
Prototype (2 stages). A production version is planned; the itch.io upload
stays Draft until then.
