# assets

Images used by the profile `README.md` in the parent folder, and the scripts that draw them.

- `header-{dark,light}.webp`: animated header (name, galaxy, five faces, name; 10 s loop). `header.py` renders the frames, `header_encode.py` packs them. The face is MediaPipe's `canonical_face_model.obj` (Apache 2.0), expected at `in/face.obj`.
- `brain.svg`: terminal and neural network, written by `brain.py` (standard library only).
- `tether.webp`, `forma.webp`, `folio.webp`: animated cards from `cards_animated.py`, which reuses the helpers in `cards.py`. Inputs, expected in `in/`: `assets/drends_qualitative.png` (TETHER repo), `docs/figures/alignment.png` (FORMA repo), `screenshots/look-liquid-glass-light.webp` (`folio-releases` repo).
- `*-still.webp`: static versions for people who ask for reduced motion.
- `contributions.py`: draws the contribution landscape. `.github/workflows/contributions.yml` runs it every day and pushes the SVG to the `output` branch, where the profile README reads it.

The image scripts need numpy, scipy, trimesh, networkx, opencv, pillow and the Ubuntu Sans font.

Sibling folder: `.github/` holds the workflows (`contributions.yml`, and an old WakaTime one that has no section to fill in the current README).
