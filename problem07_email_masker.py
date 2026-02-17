# Problem 07: Email Masker
#
# Problem Statement:
# Mask the username portion of email addresses for privacy.
# The username is everything BEFORE the '@' symbol.
# The domain is everything AFTER the '@' symbol (keep it unchanged).
#
# Masking rules for the username:
# - If length == 1: keep it as-is (e.g., "a" stays "a")
# - If length == 2: keep first character, replace second with '*' (e.g., "al" -> "a*")
# - If length >= 3: keep first and last character, replace all middle characters
#   with '*' (one star for each middle character)
#   (e.g., "samantha" has 8 chars, keep 's' and 'a', middle is 6 chars -> "s******a")
#
# Input Format:
# Line 1: An integer N (number of emails)
# Next N lines: Each line contains one email address (contains exactly one '@')
#
# Output Format:
# Print N lines, each with the masked email address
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
# Input 1: "al@example.com" -> username="al" (len 2) -> "a*" + "@example.com"
# Input 2: "samantha@domain.net" -> username="samantha" (len 8)
#          -> "s" + "******" (6 stars) + "a" + "@domain.net"
# Input 3: "bo@x.io" -> username="bo" (len 2) -> "b*" + "@x.io"
#
# Write your solution below.
