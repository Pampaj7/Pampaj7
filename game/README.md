# game

Community gradient descent, played from the profile README.

- `game.py` (standard library only): rules, landscape generator and SVG board. `game.py state.json board.svg` creates or redraws a round; adding `player direction` plays one move and prints the reply.
- A button in the README opens an issue titled `descend: <direction>`. `.github/workflows/game.yml` plays the move, pushes `state.json` and `board.svg` to the `game` branch, replies with the new board and closes the issue.
- Titles come from strangers: the workflow passes them only through environment variables, and `game.py` accepts four fixed directions and names that look like GitHub logins. 20 moves a day per player.
- `state.json` contains the position of the minimum. Reading it is data leakage.

Sibling folders: `assets/` holds the images and their scripts, `.github/` the workflows.
