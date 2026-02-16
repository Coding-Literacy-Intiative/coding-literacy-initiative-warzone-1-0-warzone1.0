# Problem 04: Ticket Queue Cleanup
#
# Problem Statement:
# A support queue lists ticket IDs in the order they will be handled.
# A separate list of canceled ticket IDs arrives. Remove every occurrence
# of any canceled ID from the queue. The relative order of all remaining
# tickets must stay the same.
#
# If multiple canceled IDs are given, remove tickets that match any of them.
# If an ID appears multiple times in the queue, remove all of its occurrences.
# If K is 0, no tickets are removed.
#
# Input Format:
# Line 1: N
# Line 2: N ticket IDs (strings)
# Line 3: K
# Line 4: K canceled ticket IDs (strings)
#
# Output Format:
# Print the remaining ticket IDs separated by a single space on one line.
# If no tickets remain, print "EMPTY".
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
# T2 and T5 are canceled, so every T2 and T5 is removed. The remaining
# tickets stay in their original order.
#
# Write your solution below.
