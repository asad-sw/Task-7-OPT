
# LLM Transcripts

> Model: GPT-5 Thinking  
> Analyst: Asad Waghdhare  
> Date: 2025-10-01

## Prompt 1: Dataset summary (`prompts/summarize_dataset.txt`)

```
Summarize the team's 2024 season trends from descriptive statistics:
- Trends by game minute (0–60), home vs away splits, opponent strength,
- Draw controls vs possession and goal differential,
- Turnover patterns in final 10 minutes,
- Shooting accuracy after long possessions.
Keep under 180 words and avoid sensitive data.
```

## Prompt 2: Coaching recommendations (`prompts/recommend_coach.txt`)

```
You are an assistant writing coaching recommendations for a women's lacrosse team based on seasonal stats.
Focus on: draw controls, turnovers under pressure, shot selection by minute and location, defensive clears.
Return: 3 operational (low-risk), 2 investigatory (medium-risk), 1 high-stakes item.
Keep each item under 35 words. Avoid naming individual students; use roles or units (e.g., "midfield line").
```

## Prompt 3: Risk tiering (`prompts/risk_tiers.txt`)

```
Given an analysis with uncertainty, assign each recommendation a risk tier:
- Operational (low risk): no personal data, reversible, cheap.
- Investigatory (medium): requires data collection or small trial.
- High-stakes (high): staffing changes or policy changes.
Return JSON with fields: item, tier, rationale.
```

## Annotated Edits (what changed and why)

- Clarified ambiguous phrasing about "fatigue" to "declining accuracy after minute 35" — backed by descriptive split.
- Removed a suggestion implying personnel changes without HR review — moved to High-stakes tier.
- Converted absolute claims ("always") to probabilistic language with CIs and effect sizes.
