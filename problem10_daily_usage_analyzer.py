# Problem 10: Daily Usage Analyzer
#
# Problem Statement:
# A monitoring system records 24 hourly usage values per day. Identify the
# day with the highest average usage (smallest index if tied). Also compute
# the percentage of all hours across all days that meet or exceed a
# threshold T, rounded to the nearest integer.
#
# Input Format:
# Line 1: D T
# Next D lines: 24 integers (hourly usage for a day)
#
# Output Format:
# Line 1: index (1-based) of the day with the highest average usage
# Line 2: integer percentage of hours >= T, rounded to nearest integer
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
# Both days have the same average, so day 1 is chosen. Half of all hours are
# at least 70.
#
# Write your solution below.
