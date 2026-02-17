# Problem 02: Cooling Fan Threshold
#
# Problem Statement:
# A server monitor collects N temperature readings. You are also given a
# threshold temperature T.
#
# Your task:
# - If ANY single reading is greater than or equal to T, print "ALERT"
# - If ALL readings are strictly less than T, print "OK"
#
# Input Format:
# Line 1: Two integers separated by a space: N (count of readings) and T (threshold)
# Line 2: N integers separated by spaces (the temperature readings)
#
# Output Format:
# Print exactly one word: "ALERT" or "OK" (without quotes)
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
# Threshold is 75. Readings: 60, 72, 75, 70, 69, 74.
# The third reading is 75, which is >= 75, so we print "ALERT".
#
# Write your solution below.
