# Problem 09: Access Matrix Audit
#
# Problem Statement:
# A system stores an access matrix for U users and R resources. Each cell is
# 'A' (allow) or 'D' (deny). For read requests, access is allowed only if the
# cell is 'A'. For write requests, access is allowed only if the cell is 'A'
# and the user has at least 2 'A' in their row and the resource has at least
# 2 'A' in its column.
#
# Input Format:
# Line 1: U R
# Next U lines: string of length R using A or D
# Next line: Q
# Next Q lines: user_index resource_index op (R or W), 1-based
#
# Output Format:
# For each query, print "ALLOW" or "DENY".
#
# Constraints:
# 1 <= U, R <= 2000
# 1 <= Q <= 10^5
#
# Sample Input:
# 3 4
# ADAA
# DDDA
# AADA
# 4
# 1 1 R
# 1 2 R
# 1 1 W
# 3 2 W
#
# Sample Output:
# ALLOW
# DENY
# ALLOW
# DENY
#
# Explanation:
# Write access needs the cell allowed plus row and column thresholds.
#
# Write your solution below.
