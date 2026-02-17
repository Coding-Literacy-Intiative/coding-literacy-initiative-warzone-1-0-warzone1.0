# Problem 01: Badge Tap Logger
#
# Problem Statement:
# A security system logs every badge tap. Each log entry contains:
# - A timestamp in HH:MM format (e.g., 09:00)
# - A user ID (a string with no spaces)
# - An action: either "IN" or "OUT"
#
# You are given a target user ID and N log entries.
# Your task: Count how many times the target user performed an "IN" action
# and how many times they performed an "OUT" action.
#
# Ignore all log entries for other users.
#
# Input Format:
# Line 1: target_user (a string, the user you're tracking)
# Line 2: N (an integer, the number of log lines)
# Next N lines: Each contains three space-separated values:
#               "HH:MM user_id action"
#               where HH:MM is time, user_id is a string, action is IN or OUT
#
# Output Format:
# Print two integers separated by a space: in_count out_count
# - in_count: number of IN actions by the target user
# - out_count: number of OUT actions by the target user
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
# Target user is u10.
# Line 1: u10 IN -> count IN
# Line 2: u11 IN -> ignore (different user)
# Line 3: u10 OUT -> count OUT
# Line 4: u10 IN -> count IN
# Line 5: u10 OUT -> count OUT
# Total: 2 IN, 2 OUT
#
# Write your solution below.
