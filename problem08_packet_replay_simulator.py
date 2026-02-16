# Problem 08: Packet Replay Simulator
#
# Problem Statement:
# A replay tool receives packets with timestamps (ms) and sizes (bytes). It
# buffers packets up to capacity C and drains the buffer at a constant rate
# R bytes per ms. When a packet arrives, the buffer first drains based on the
# time since the previous packet. If the new packet does not fit, it is
# dropped.
#
# Input Format:
# Line 1: N C R
# Next N lines: time size
#
# Output Format:
# Three integers: processed dropped final_buffer
#
# Constraints:
# 1 <= N <= 10^5
# 0 <= time <= 10^9, non-decreasing
# 1 <= size <= 10^6
# 1 <= C <= 10^9
# 0 <= R <= 10^6
#
# Sample Input:
# 4 10 2
# 0 6
# 2 5
# 5 4
# 9 6
#
# Sample Output:
# 4 0 6
#
# Explanation:
# The buffer drains between packets. All packets fit, and the final buffer is 6.
#
# Write your solution below.
