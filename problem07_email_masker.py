# Problem 07: Email Masker
#
# Problem Statement:
# For privacy, mask the username part of each email. Keep the first and last
# character of the username and replace the middle with '*'. If the username
# length is 1, keep it as-is. If length is 2, keep the first character and
# mask the second.
#
# Input Format:
# Line 1: N
# Next N lines: email address
#
# Output Format:
# N lines: masked email address
#
# Constraints:
# 1 <= N <= 10^4
# Email addresses contain exactly one '@'
#
# Sample Input:
# 3
# al@example.com
# samantha@domain.net
# bo@x.io
#
# Sample Output:
# a*@example.com
# s******a@domain.net
# b*@x.io
#
# Explanation:
# Only the username is masked; the domain is unchanged.
#
# Write your solution below.
