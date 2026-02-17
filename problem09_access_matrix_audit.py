# Problem 09: Access Matrix Audit
#
# Problem Statement:
# You have an access control matrix with U users (rows) and R resources (columns).
# Each cell is either 'A' (allow) or 'D' (deny).
#
# You will receive Q access queries. Each query specifies:
# - A user (1-based index)
# - A resource (1-based index)
# - An operation: 'R' (read) or 'W' (write)
#
# Access rules:
# For READ ('R'):
#   - Allow if matrix[user][resource] == 'A'
#   - Otherwise deny
#
# For WRITE ('W'):
#   - Allow if ALL of the following are true:
#     1. matrix[user][resource] == 'A'
#     2. The user's row has at least 2 'A' cells total
#     3. The resource's column has at least 2 'A' cells total
#   - Otherwise deny
#
# Input Format:
# Line 1: Two integers U R (users and resources)
# Next U lines: Each is a string of exactly R characters ('A' or 'D')
#               Line i represents user i's permissions (1-based)
# Next line: An integer Q (number of queries)
# Next Q lines: Each has three space-separated values:
#               user_index resource_index operation
#               Indices are 1-based. Operation is 'R' or 'W'.
#
# Output Format:
# For each query, print "ALLOW" or "DENY" on a separate line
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
# Matrix (3 users, 4 resources):
# User 1: ADAA (row has 3 'A's)
# User 2: DDDA (row has 1 'A')
# User 3: AADA (row has 3 'A's)
# Resource columns: [A,D,A][D,D,A][A,D,D][A,A,A] -> counts: [2,1,2,3]
#
# Query 1: user=1, resource=1, op=R -> matrix[1][1]='A' -> ALLOW
# Query 2: user=1, resource=2, op=R -> matrix[1][2]='D' -> DENY
# Query 3: user=1, resource=1, op=W -> cell='A', row has 3>=2, col has 2>=2 -> ALLOW
# Query 4: user=3, resource=2, op=W -> cell='A', row has 3>=2, but col has 1<2 -> DENY
#
# Write your solution below.
