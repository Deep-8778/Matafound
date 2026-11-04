# MataFound Matching Algorithm

## CORE 1 Process

1. Read lost and found reports.
2. Filter records by category and date.
3. Calculate similarity scores.
4. Keep matches scoring at least 65%.
5. Rank matches from highest to lowest.
6. Return up to three matches.

## Scoring Weights

| Criterion | Weight |
|---|---:|
| Location | 30% |
| Date | 25% |
| Unique Features | 20% |
| Description | 15% |
| Color | 10% |
| Total | 100% |

## Comparison Methods

- Location: Exact text comparison
- Color: Exact text comparison
- Date: Similarity decreases with each day
- Description: Compares overlapping words
- Unique Features: Exact text comparison

## Tie-Breaking Order

1. Unique Features
2. Location
3. Date
4. Description
5. Color

## CORE 2

The new matching rules will be finalized
after team discussion.
