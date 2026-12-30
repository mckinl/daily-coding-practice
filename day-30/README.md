# Day 30: coin change

Dynamic programming for the fewest coins that make a target amount.
`dp[a]` holds the fewest coins for amount `a`; building up from 0,
each amount tries every coin that fits and takes one plus the best
result for the remainder. That is O(amount * len(coins)) time and
O(amount) space, and amounts that cannot be formed return -1.

Run it with:

```bash
python3 day-30/coin_change.py
```
