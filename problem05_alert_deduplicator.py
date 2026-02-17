# Problem 05: Alert Deduplicator
#
# Problem Statement:
# You receive N alert messages in order. Some consecutive alerts are duplicates.
# Your task: Remove consecutive duplicates and output the cleaned list.
#
# Two messages are considered duplicates if:
# - After trimming leading/trailing whitespace from both
# - They are equal when compared case-insensitively
#
# Keep only the FIRST occurrence of each consecutive group.
# Preserve the exact text (with original case) of the first occurrence.
#
# Non-consecutive duplicates are NOT removed.
#
# Input Format:
# Line 1: An integer N (number of alert messages)
# Next N lines: Each line is an alert message (may contain spaces and mixed case)
#
# Output Format:
# Line 1: An integer M (number of alerts after removing consecutive duplicates)
# Next M lines: The deduplicated alert messages, each trimmed of extra spaces
#
# Constraints:
# 1 <= N <= 10^4
# Each alert line length <= 200
#
# Sample Input:
# 6
# Disk Full
# disk full
# Network Down
# Network Down 
# Power Restored
# POWER RESTORED
#
# Sample Output:
# 3
# Disk Full
# Network Down
# Power Restored
#
# Explanation:
# Read 6 alerts:
# 1. "Disk Full" -> keep (first occurrence)
# 2. "disk full" -> skip (duplicate of line 1 after case-insensitive compare)
# 3. "Network Down" -> keep (different from line 2)
# 4. "Network Down " -> skip (duplicate of line 3 after trimming)
# 5. "Power Restored" -> keep (different from line 4)
# 6. "POWER RESTORED" -> skip (duplicate of line 5 after case-insensitive compare)
# Result: 3 alerts
#
# Write your solution below.
