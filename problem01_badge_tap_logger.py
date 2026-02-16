# Problem 01: Badge Tap Logger
#
# Problem Statement:
# A security system records badge taps as log lines. Each line has a time,
# a user ID, and an action (IN or OUT). Given a target user ID, count how
# many IN and OUT actions appear for that user.
#
# Input Format:
# Line 1: target_user (string)
# Line 2: N (number of log lines)
# Next N lines: "HH:MM user_id action"
#
# Output Format:
# Two integers: in_count out_count
#
# Constraints:
# 1 <= N <= 10^4
# user_id and action have no spaces
# action is either IN or OUT
#
# Sample Input:
# u10
# 5
# 09:00 u10 IN
# 09:05 u11 IN
# 12:00 u10 OUT
# 12:30 u10 IN
# 18:00 u10 OUT
#
# Sample Output:
# 2 2
#
# Explanation:
# The target user u10 appears twice with IN and twice with OUT.
#
# Write your solution below.
