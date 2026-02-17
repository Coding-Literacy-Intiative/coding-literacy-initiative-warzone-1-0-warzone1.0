# Problem 04: Ticket Queue Cleanup
#
# Problem Statement:
# A support queue contains ticket IDs. A list of canceled IDs arrives and
# all matching tickets must be removed from the queue. Preserve the order of
# the remaining tickets.
#
# Input Format:
# Line 1: N
# Line 2: N ticket IDs (strings)
# Line 3: K
# Line 4: K canceled ticket IDs (strings)
#
# Output Format:
# Remaining ticket IDs separated by spaces, or "EMPTY" if none remain.
#
# Constraints:
# 1 <= N <= 10^5
# 0 <= K <= 10^5
# Ticket IDs contain no spaces
#
# Sample Input:
# 8
# T1 T2 T3 T2 T4 T5 T2 T6
# 2
# T2 T5
#
# Sample Output:
# T1 T3 T4 T6
#
# Explanation:
# All occurrences of T2 and T5 are removed, order is preserved.
#
# Write your solution below.
