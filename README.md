# Fitness Data Analysis

## Project Overview

Fitness Data Analysis is a Python data analysis project that explores the relationship between nutrition, physical activity, sleep, training type, and weight change over a 21-day period.

The main objective is to understand which lifestyle patterns appear during weight loss and how variables such as calories, protein, steps, and sleep relate to changes in body weight.

## Dataset Description

The dataset is a 21-day fitness tracking dataset created with Python and Pandas. Each row represents one day of fitness data.

### Columns

| Column | Description |
| --- | --- |
| `Date` | Daily date for the 21-day period |
| `Weight` | Body weight in kilograms |
| `Calories` | Daily calorie intake |
| `Protein` | Daily protein intake in grams |
| `Steps` | Daily step count |
| `SleepHours` | Hours of sleep per night |
| `Training` | Training type for the day |

The weight data starts around 98 kg and ends around 96 kg. It includes realistic daily fluctuations, small rebounds, and plateaus while maintaining an overall downward trend.

## Analysis Questions

### Q1 Weight Trend Analysis

This analysis examines how weight changes across the 21-day period using a line chart.

![Weight Trend](outputs/weight_trend.png)

### Q2 Training Type Comparison

This analysis compares average calories, protein, steps, and sleep hours across selected training types: Strength, Cardio, and Rest.

![Training Type Comparison](outputs/training_type_comparison.png)

### Q3 Correlation Analysis

This analysis calculates correlations between weight, calories, protein, steps, and sleep hours, then visualizes the relationships with a heatmap.

![Correlation Heatmap](outputs/correlation_heatmap.png)

### Q4 Lowest Weight Period Analysis

This analysis defines the lowest-weight period as the final 7 days of the dataset and compares it with the first 7 days.

![Lowest Weight Period Comparison](outputs/lowest_weight_period_comparison.png)

## Key Findings

- Weight decreased from about 98 kg to about 96 kg over the 21-day period.
- The weight trend was not perfectly linear. It included realistic fluctuations, small rebounds, and short plateaus.
- Strength training days had the highest average protein intake, steps, and sleep among the compared training types.
- Rest days had the highest average calories in the training type comparison.
- Protein and steps had the strongest positive correlation in the dataset.
- Calories and weight also showed a strong positive relationship.
- The final 7 days had lower average weight and lower average calories than the first 7 days.
- The final 7 days also had higher average protein and higher average steps, while sleep stayed about the same.

## What I Learned

- Pandas is useful for creating, filtering, grouping, and summarizing structured fitness data.
- Line charts are effective for showing trends over time, especially weight change.
- Grouped averages make it easier to compare habits across different training types.
- Correlation analysis helps identify relationships between variables, but it does not prove cause and effect.
- A lower-weight period may be associated with lower calories, higher activity, and higher protein intake, but other factors can also influence short-term weight changes.

## Future Improvements

- Use a larger dataset covering several months instead of only 21 days.
- Add more variables such as water intake, sodium, stress, workout intensity, and body measurements.
- Use Seaborn to create more polished statistical visualizations.
- Add moving averages to smooth daily weight fluctuations.
- Separate the project into reusable functions or notebooks for clearer presentation.
- Export the dataset to CSV for easier reuse and sharing.

## Tools Used

- Python
- Pandas
- Matplotlib
- Seaborn
- Codex
