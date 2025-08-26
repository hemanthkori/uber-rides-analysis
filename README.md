# Uber Rides Data Analysis

This project performs an exploratory analysis on a synthetic Uber rides dataset using **Pandas** and **Matplotlib**.

## Files

- `uber_rides.csv` — Synthetic dataset containing date/time, latitude, longitude, hour of day, and distance for 1000 rides.
- `analysis.py` — Python script that cleans the data, calculates ride frequency by hour, and computes average distance by hour. It also saves a bar chart (`rides_by_hour_plot.png`) and a CSV of average distances by hour.
- `rides_by_hour.png` — Pre-generated bar chart illustrating the frequency of rides across different hours.

## How to run

```
python analysis.py
```

## Findings

- Ride demand peaks during typical commute hours (around 8 AM and 5 PM).
- Average ride distance varies by hour, indicating different patterns of travel behavior throughout the day.

## Visualization

The bar chart below shows how the frequency of rides varies by hour of the day. Peaks correspond to common commute times.

![Rides by Hour](rides_by_hour.png)

