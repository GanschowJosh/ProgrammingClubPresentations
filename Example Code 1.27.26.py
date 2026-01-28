from random import randint, choice
from collections import defaultdict
import sys
sys.setrecursionlimit(10**9)

# MIN, MAX = 1, 10**4
# n,q = 1000, 10_000_000


# arr = [randint(MIN, MAX) for _ in range(n)]
# pref = [0]*(n+1)
# for i in range(n):
#   pref[i+1] = pref[i] + arr[i]

# range_sum = lambda l,r:pref[r+1]-pref[l]

# for _ in range(q):
#   range_sum(randint(0, n-1), randint(0, n-1))


# def range_sum(arr, l, r):
#   s = 0
#   for i in range(l, r+1):
#     s += arr[i]
#   return s

# arr = [randint(MIN, MAX) for _ in range(n)]

# for _ in range(q):
#   range_sum(arr, randint(0, n-1), randint(0, n-1))


# alphabet = "abcdefghijklmnopqrstuvwxyz"

# string = "".join(choice(alphabet) for _ in range(1000))

# occur = defaultdict(int)
# for char in string:
#   occur[char] += 1

# count_occurrences = lambda char: occur[char]

# queries = 10_000_000
# for _ in range(queries):
#   count_occurrences(choice(alphabet))



# def fib(n):
#   if n <= 1: return n
#   return fib(n-1) + fib(n-2)

# fib(10) # <- 55
# fib(20) # <- 6765

# fib(100_000) # <- problem!

# def tabular_fib(n):
#   series = [0]*(n+1)
#   series[0] = 1
#   series[1] = 1
#   for i in range(2, n+1):
#     series[i] = series[i-1]+series[i-2]
#   return series[-1]

# tabular_fib(100_000) # <- 0.283 seconds


memo = {}
def memoize_fib(n):
  if n in memo: return memo[n]
  if n <= 1: return 1
  memo[n] = memoize_fib(n-1) + memoize_fib(n-2)
  return memo[n]

memoize_fib(100_000) # <- 0.282 seconds

# s = "abracadabra"
# n = len(s)

# B,B1 = 31, 131
# M,M1 = 10**9 + 7, 10**9+9

# H = [0]*(n+1)
# H1 = [0]*(n+1)
# P = [1]*(n+1)
# P1 = [1]*(n+1)

# for i in range(1, n+1):
#   P[i] = (P[i-1]*B)%M
#   P1[i] = (P1[i-1]*B1)%M1
#   H[i] = (H[i-1]*B + ord(s[i-1]))%M
#   H1[i] = (H1[i-1]*B1 + ord(s[i-1]))%M1

# def get_hash(l,r):
#   return (H[r+1] - H[l]*P[r-l+1])%M

# def get_hash1(l, r):
#   return (H1[r+1] - H1[l]*P1[r-l+1])%M1

# def are_equal(l1, r1, l2, r2):
#   h = (get_hash(l1,r1)==get_hash(l2,r2))
#   h1 = (get_hash1(l1,r1)==get_hash1(l2,r2))
#   return h and h1

