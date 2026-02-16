# Problem 05: Alert Deduplicator
#
# Problem Statement:
# Alert messages are logged in order. Consecutive duplicates (ignoring case
# and extra spaces) should be collapsed into a single alert. Output the
# cleaned list.
#
# Input Format:
# Line 1: N
# Next N lines: alert message (may contain spaces)
#
# Output Format:
# Line 1: M (number of alerts after cleanup)
# Next M lines: cleaned alert messages (trimmed)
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
# After trimming and case-insensitive comparison, consecutive duplicates are
# removed.
#
# Write your solution below.
