# Problem 03: Shift Pattern Banner
#
# Problem Statement:
# Print a square grid of size N x N using three characters: X, D, and N.
#
# Rules:
# - The main diagonal (where row index == column index) uses 'X'
# - Cells ABOVE the diagonal (where column index > row index) use 'D'
# - Cells BELOW the diagonal (where column index < row index) use 'N'
#
# Use 0-based indexing when thinking about rows and columns.
# Row 0 is the first line, column 0 is the first character.
#
# Input Format:
# Line 1: An integer N (the size of the square grid)
#
# Output Format:
# Print N lines, each containing exactly N characters (no spaces between them)
#
# Constraints:
# 1 <= N <= 50
#
# Sample Input:
# 4
#
# Sample Output:
# XDDD
# NXDD
# NNXD
# NNNX
#
# Explanation:
# For N=4, we have a 4x4 grid.
# Row 0: [0,0]=X [0,1]=D [0,2]=D [0,3]=D -> XDDD
# Row 1: [1,0]=N [1,1]=X [1,2]=D [1,3]=D -> NXDD
# Row 2: [2,0]=N [2,1]=N [2,2]=X [2,3]=D -> NNXD
# Row 3: [3,0]=N [3,1]=N [3,2]=N [3,3]=X -> NNNX
#
# Write your solution below.
