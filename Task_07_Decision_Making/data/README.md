
# Data Folder

This project expects **season-level** game logs and **player-level** stats kept locally (not tracked by git).  
You indicated the following files:

- `2024_players.csv` — Player statistics for the 2024 season
- `2025_players.csv` — Player statistics for the 2025 season
- `2024_games.csv`   — Game data for the 2024 season
- `2025_games.csv`   — Game data for the 2025 season

> Keep these files in this `data/` folder.

## Expected files

At minimum, provide **one** season of game-level data (`YYYY_games.csv`). Player-level data (`YYYY_players.csv`) is optional but recommended.

- Game-level: `2024_games.csv` and/or `2025_games.csv`  
- Player-level: `2024_players.csv` and/or `2025_players.csv`

You can run scripts per-season, e.g.:

# 2024 analysis
python scripts/00_descriptives.py --data data/2024_games.csv --player_data data/2024_players.csv

# 2025 analysis
python scripts/00_descriptives.py --data data/2025_games.csv --player_data data/2025_players.csv


If your column names differ from the defaults below, pass a JSON rename map with `--rename_map path/to/map.json`.

## Minimum required columns (flexible but recommended)

### For game-level files (`YYYY_games.csv`)
- `game_date` (YYYY-MM-DD)
- `opponent` (str)
- `home_away` (`"Home"`, `"Away"` or `"Neutral"` accepted)
- `goals_for`, `goals_against` (int)
- `shots_on_goal`, `turnovers`, `ground_balls`, `draw_controls` (int)
- **Optional:** `possession_time`, `shot_clock_violations`, `clears`, `saves`, `opponent_strength`

### For player-level files (`YYYY_players.csv`)
- `player` (str), `game_date` (date)
- `position` (e.g., A/M/D/G)
- `class_year` (FR/SO/JR/SR/GR)
- `minutes`, `shots`, `goals`, `assists`, `turnovers`, `ground_balls`, `caused_turnovers`
- **Optional:** `xgoals`, `shot_distance_m`, `on_draw_unit` (bool)


