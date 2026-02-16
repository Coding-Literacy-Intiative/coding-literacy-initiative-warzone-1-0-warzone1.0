# Problem 06: Inventory Delta
#
# Problem Statement:
# Two daily inventory snapshots list quantities for the same items in the
# same order. Compute the per-item change and the net change across all
# items.
#
# Input Format:
# Line 1: N
# Line 2: N integers (day 1 counts)
# Line 3: N integers (day 2 counts)
#
# Output Format:
# Line 1: N integers of (day2 - day1)
# Line 2: "NET X" where X is the sum of all deltas
#
# Constraints:
# 1 <= N <= 10^5
# -10^6 <= counts <= 10^6
#
# Sample Input:
# 5
# 10 0 7 3 5
# 12 1 4 3 9
#
# Sample Output:
# 2 1 -3 0 4
# NET 4
#
# Explanation:
# Each delta is day2 - day1; the net change is their sum.
#
# Write your solution below.
