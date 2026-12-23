# assets

Images used by the profile `README.md` in the parent folder, and the scripts that draw them.

- `header-{dark,light}.webp`: animated header (name, galaxy, five faces, name; 10 s loop). `header.py` renders the frames, `header_encode.py` packs them. The face is MediaPipe's `canonical_face_model.obj` (Apache 2.0), expected at `in/face.obj`.
- `terminal.py`: draws the terminal with the latest public commits and releases, and the neural network. Public repositories only.
- `move-*.svg`: buttons of the game in `game/`.
- `stereogram.webp`: autostereogram of the same face; `stereogram-solved.webp`: its disparity, recovered by block matching. Both from `stereogram.py`, which prints the error.
- `tether.webp`, `forma.webp`, `folio.webp`: animated cards from `cards_animated.py`, which reuses the helpers in `cards.py`. Inputs, expected in `in/`: `assets/drends_qualitative.png` (TETHER repo), `docs/figures/alignment.png` (FORMA repo), `screenshots/look-liquid-glass-light.webp` (`folio-releases` repo).
- `*-still.webp`: static versions for people who ask for reduced motion.
- `contributions.py`: draws the contribution landscape. `.github/workflows/contributions.yml` runs it and `terminal.py` every 6 hours and pushes the SVGs to the `output` branch, where the profile README reads them.

The image scripts need numpy, scipy, trimesh, networkx, opencv, pillow and the Ubuntu Sans font.

Sibling folders: `game/` holds the game played through issues; `.github/` holds the workflows (`contributions.yml`, `game.yml`, and an old WakaTime one that has no section to fill in the current README).
