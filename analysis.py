import pandas as pd
import matplotlib.pyplot as plt

# Load data
rides = pd.read_csv('uber_rides.csv', parse_dates=['DateTime'])

# Data cleaning (no missing values in synthetic data)

# Ride frequency by hour
time_counts = rides['Hour'].value_counts().sort_index()
plt.figure(figsize=(8,4))
plt.bar(time_counts.index, time_counts.values)
plt.title('Ride Frequency by Hour')
plt.xlabel('Hour of Day')
plt.ylabel('Number of Rides')
plt.tight_layout()
plt.savefig('rides_by_hour_plot.png')
plt.close()

# Calculate average distance by hour
avg_distance = rides.groupby('Hour')['Distance'].mean()
avg_distance.to_csv('avg_distance_by_hour.csv')

print('Analysis complete.')
