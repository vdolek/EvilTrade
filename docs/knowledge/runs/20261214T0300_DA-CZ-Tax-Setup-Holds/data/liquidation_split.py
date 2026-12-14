"""Own illustration (low confidence): tax on liquidating a monthly-plan ETF holding in one
calendar year versus two, under the reading that ALL securities proceeds, including lots
exempt under the 3-year test, count toward the 100 000 CZK sum of s. 4(1)(t) ITA.
Assumptions (stated, not sourced): 1 000 CZK bought every month for N years, constant 7 %
gross return a year (0.14 % TER ignored), FIFO lot matching, 15 % tax, no costs."""
import sys
def run(monthly=1000.0, years=10, r=0.07, tax=0.15, limit=100_000):
    m = (1 + r) ** (1 / 12) - 1
    n = years * 12
    lots = [(i, monthly * (1 + m) ** (n - i)) for i in range(n)]  # (month bought, value now)
    total = sum(v for _, v in lots)
    young = [(i, v) for i, v in lots if n - i <= 36]               # held 3 years or less
    young_value = sum(v for _, v in young)
    young_gain = sum(v - monthly for _, v in young)
    one_year_tax = tax * young_gain if total > limit else 0.0
    # split: sell old (exempt) lots in year 1 up to the limit is pointless under the
    # 'all count' reading; instead sell so that each year's proceeds <= limit where possible
    years_needed = -(-total // limit)
    return total, young_value, young_gain, one_year_tax, years_needed
for mo, yrs in [(1000, 10), (500, 10), (1000, 5), (400, 10)]:
    t, yv, yg, tx, yn = run(mo, yrs)
    print(f"monthly {mo:>5} CZK, {yrs:>2} y: holding {t:9.0f} CZK; lots <=3 y {yv:8.0f} CZK, their gain {yg:7.0f} CZK;"
          f" tax if all sold in one year {tx:6.0f} CZK; calendar years needed to keep each year <=100k: {int(yn)}")
