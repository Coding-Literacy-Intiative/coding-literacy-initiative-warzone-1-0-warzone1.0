# Problem 06: Inventory Delta
#
# Problem Statement:
# You have inventory counts for N items on two consecutive days.
# Both days list the same items in the same order.
#
# Your task:
# 1. For each item, compute the change: (day2_count - day1_count)
# 2. Compute the net change: sum of all the individual changes
#
# Input Format:
# Line 1: An integer N (number of items)
# Line 2: N space-separated integers (day 1 inventory counts)
# Line 3: N space-separated integers (day 2 inventory counts)
#
# Output Format:
# Line 1: N space-separated integers (the deltas: day2[i] - day1[i])
# Line 2: The text "NET " followed by an integer (the sum of all deltas)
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
# Day 1: [10, 0, 7, 3, 5]
# Day 2: [12, 1, 4, 3, 9]
# Deltas: [12-10, 1-0, 4-7, 3-3, 9-5] = [2, 1, -3, 0, 4]
# Net change: 2 + 1 + (-3) + 0 + 4 = 4
#
# Write your solution below.
