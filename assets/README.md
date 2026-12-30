# assets

ASCII images used by the profile `README.md` in the parent folder, and the scripts that draw them.

- `engine.py`: small ASCII renderer. Turns grids of brightness and colour into characters (chosen by how much ink they use) and draws strokes along strong edges.
- `header.py`: renders the header frames (name, galaxy, five faces, name) from the 3D points defined in `points.py`; `header_encode.py` packs them into `header-{dark,light}.webp`. The face is MediaPipe's `canonical_face_model.obj` (Apache 2.0), expected at `in/face.obj`.
- `cards.py`: `terminal.webp`, `tether.webp`, `forma.webp`, `folio.webp`. Inputs, expected in `in/`: `assets/drends_qualitative.png` (TETHER repo) as `TETHER-drends_qualitative.png`, `docs/figures/alignment.png` (FORMA repo) as `FORMA-alignment.png`. The Folio card is drawn by hand, it is not a screenshot.
- `*-still.webp`: static versions for people who ask for reduced motion.
- `contributions.py` (standard library only): contributions as an ASCII city. `.github/workflows/contributions.yml` runs it every day and pushes the SVG to the `output` branch, where the profile README reads it.

The image scripts need numpy, scipy, trimesh, networkx, opencv, pillow and the DejaVu Sans Mono and Ubuntu Sans fonts.

Sibling folder: `.github/` holds the workflows (`contributions.yml`, and an old WakaTime one that has no section to fill in the current README).
