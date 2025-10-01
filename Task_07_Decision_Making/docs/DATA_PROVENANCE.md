
# Data Provenance & Scope

- **Source:** Team stat crew exports and/or publicly available box scores for Syracuse University women's lacrosse (season 2024).  
- **Collector:** Team analytics staff and/or sports information office.  
- **Scope:** Regular season + postseason games; per-game aggregates and optional player-game rows.  
- **Privacy:** Player names are not required; all analyses operate on aggregates or anonymized roles (A/M/D/G). If names are present locally, they are not committed to the repository.  
- **Known Limitations:**
  - Box-score fields can be inconsistently defined across venues (e.g., what counts as a 'turnover under pressure').
  - Opponent strength adjustments may be coarse without full league ELOs.
  - Possession-time is sometimes missing; scripts use robust alternatives (draw controls, shots, turnovers) to proxy possession.
