# Problem 02: Cooling Fan Threshold
#
# Problem Statement:
# A server reports temperature readings. If any reading is at least a
# threshold T, the cooling system should trigger an alert. Otherwise the
# system is OK.
#
# Input Format:
# Line 1: N T
# Line 2: N integers representing readings
#
# Output Format:
# Print "ALERT" if any reading >= T, otherwise print "OK".
#
# Constraints:
# 1 <= N <= 10^5
# -50 <= reading <= 150
#
# Sample Input:
# 6 75
# 60 72 75 70 69 74
#
# Sample Output:
# ALERT
#
# Explanation:
# The reading 75 meets the threshold, so an alert is required.
#
# Write your solution below.
