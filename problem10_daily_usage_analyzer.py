# Problem 10: Daily Usage Analyzer
#
# Problem Statement:
# You have usage data for D days. Each day has exactly 24 hourly readings.
# You also have a threshold value T.
#
# Your tasks:
# 1. Find the day with the HIGHEST average usage.
#    - Average of a day = sum of its 24 values / 24
#    - If multiple days tie for highest average, choose the one with the
#      SMALLEST index (i.e., the earliest day)
#    - Return the 1-based index of this day
#
# 2. Compute what percentage of ALL hourly readings (across all D days)
#    are >= T.
#    - Total hours = D * 24
#    - Count how many readings are >= T
#    - Percentage = (count / total_hours) * 100
#    - Round to the NEAREST integer (standard rounding: 0.5 rounds up)
#
# Input Format:
# Line 1: Two integers D T (number of days, threshold)
# Next D lines: Each line has 24 space-separated integers (hourly usage for that day)
#
# Output Format:
# Line 1: An integer (1-based index of the day with highest average)
# Line 2: An integer (percentage of hours >= T, rounded to nearest int)
#
# Constraints:
# 1 <= D <= 1000
# 0 <= usage <= 10^6
# 0 <= T <= 10^6
#
# Sample Input:
# 2 70
# 60 60 60 60 60 60 60 60 60 60 60 60 70 70 70 70 70 70 70 70 70 70 70 70
# 80 80 80 80 80 80 80 80 80 80 80 80 50 50 50 50 50 50 50 50 50 50 50 50
#
# Sample Output:
# 1
# 50
#
# Explanation:
# Day 1: twelve 60s and twelve 70s -> sum = 12*60 + 12*70 = 720 + 840 = 1560
#        average = 1560 / 24 = 65
# Day 2: twelve 80s and twelve 50s -> sum = 12*80 + 12*50 = 960 + 600 = 1560
#        average = 1560 / 24 = 65
# Both have the same average, so choose day 1 (smaller index).
#
# Threshold T=70:
# Day 1: twelve 70s are >= 70 (the twelve 60s are not)
# Day 2: twelve 80s are >= 70 (the twelve 50s are not)
# Total: 24 out of 48 hours are >= 70 -> 24/48 = 0.5 = 50%
#
# Write your solution below.
