# Problem 08: Packet Replay Simulator
#
# Problem Statement:
# A buffer system processes packets. Each packet has a timestamp (in ms) and
# a size (in bytes). The buffer has a maximum capacity C bytes and drains at
# a constant rate R bytes per millisecond.
#
# Processing rules (strictly in this order for each packet):
# 1. Calculate elapsed time since the previous packet (for the first packet, time is 0)
# 2. Drain the buffer: reduce current buffer by (elapsed_time * R) bytes
#    (buffer cannot go below 0)
# 3. Try to add the new packet:
#    - If (current_buffer + packet_size) <= C: add it (mark as processed)
#    - Otherwise: drop the packet (do NOT add it, mark as dropped)
#
# Input Format:
# Line 1: Three integers N C R
#         N = number of packets, C = buffer capacity, R = drain rate
# Next N lines: Each has two integers: time size (timestamp in ms, packet size in bytes)
#               Timestamps are non-decreasing.
#
# Output Format:
# Print three integers separated by spaces: processed dropped final_buffer
# - processed: count of packets successfully added
# - dropped: count of packets that didn't fit
# - final_buffer: buffer size after all packets are processed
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
# Capacity C=10, drain rate R=2 bytes/ms, buffer starts at 0.
# Packet 1 (t=0, size=6): elapsed=0, drain=0, buffer=0, add 6 -> buffer=6, processed
# Packet 2 (t=2, size=5): elapsed=2, drain=2*2=4, buffer=6-4=2, 2+5=7<=10 -> buffer=7, processed
# Packet 3 (t=5, size=4): elapsed=3, drain=3*2=6, buffer=7-6=1, 1+4=5<=10 -> buffer=5, processed
# Packet 4 (t=9, size=6): elapsed=4, drain=4*2=8, buffer=5-8=0, 0+6=6<=10 -> buffer=6, processed
# Result: 4 processed, 0 dropped, final buffer = 6
#
# Write your solution below.
