#!/usr/bin/env python3
"""Estimated-tax and set-aside calculator for a single-member LLC or sole proprietor.

From The "Pro Enough" Guide to Starting a Small Business. Standard library only.
Uses 2026 US federal figures (single filer). It is a planning sketch, NOT tax
advice: it ignores state tax, credits, other deductions and many special cases.

  python3 code/set_aside.py                      # the guide's example (Priya)
  python3 code/set_aside.py --profit 90000 --prior-tax 12000 --prior-agi 95000
"""
from __future__ import annotations

import argparse

# 2026 federal figures (IRS Rev. Proc. 2025-32, SSA). Check for updates each year.
STANDARD_DEDUCTION_SINGLE = 16_100
BRACKETS_SINGLE = [            # (upper edge of bracket, rate)
    (12_400, 0.10), (50_400, 0.12), (105_700, 0.22), (201_775, 0.24),
    (256_225, 0.32), (640_600, 0.35), (float("inf"), 0.37),
]
SS_WAGE_BASE = 184_500         # Social Security portion of SE tax stops here
SE_FACTOR = 0.9235             # only 92.35% of net profit is subject to SE tax
SS_RATE, MEDICARE_RATE = 0.124, 0.029
ADDL_MEDICARE_RATE = 0.009     # Form 8959 Additional Medicare Tax (not half-deductible)
ADDL_MEDICARE_THRESHOLD_SINGLE = 200_000
QBI_RATE = 0.20
QBI_THRESHOLD_SINGLE = 201_750  # below this, the simple 20% rule applies


def income_tax(taxable: float) -> float:
    """Tax on taxable income using the 2026 single brackets."""
    tax, lower = 0.0, 0.0
    for upper, rate in BRACKETS_SINGLE:
        if taxable > lower:
            tax += (min(taxable, upper) - lower) * rate
        lower = upper
    return tax


def se_tax(profit: float, w2_wages: float = 0.0) -> float:
    """Regular self-employment tax (Schedule SE) on net profit."""
    base = max(profit, 0) * SE_FACTOR
    if base < 400:
        return 0.0
    ss_room = max(SS_WAGE_BASE - w2_wages, 0)
    return min(base, ss_room) * SS_RATE + base * MEDICARE_RATE


def additional_medicare_tax(profit: float, w2_wages: float = 0.0) -> float:
    """Form 8959 Part II 0.9% Additional Medicare Tax on SE earnings above $200,000."""
    base = max(profit, 0) * SE_FACTOR
    if base < 400:
        return 0.0
    room = max(ADDL_MEDICARE_THRESHOLD_SINGLE - w2_wages, 0)
    return max(base - room, 0) * ADDL_MEDICARE_RATE


def estimate(profit: float, other_income: float = 0.0, w2_wages: float = 0.0) -> dict:
    """Rough federal tax on one year of business profit plus other income."""
    se = se_tax(profit, w2_wages)
    addl_med = additional_medicare_tax(profit, w2_wages)
    half_se = se / 2                   # IRC § 164(f): only regular SE tax is half-deductible
    agi = profit + other_income - half_se
    before_qbi = max(agi - STANDARD_DEDUCTION_SINGLE, 0)
    qbi_base = max(profit - half_se, 0)
    if before_qbi <= QBI_THRESHOLD_SINGLE:
        qbi = min(QBI_RATE * qbi_base, QBI_RATE * before_qbi)
        if qbi_base >= 1_000:          # 2026+ minimum deduction ($1,000+ active QBI)
            qbi = max(qbi, min(400, before_qbi))
    else:
        qbi = 0.0                      # above threshold: limits apply; see a CPA
    taxable = max(before_qbi - qbi, 0)
    inc = income_tax(taxable)
    return {"profit": profit, "se_tax": se, "addl_medicare": addl_med,
            "half_se": half_se, "agi": agi,
            "qbi": qbi, "taxable": taxable, "income_tax": inc,
            "total": se + addl_med + inc}


def safe_harbor(this_year_total: float, prior_tax: float | None, prior_agi: float) -> float:
    """Smallest required annual payment under the federal safe-harbor rules."""
    current = 0.90 * this_year_total
    if prior_tax is None:
        return current
    prior = prior_tax * (1.10 if prior_agi > 150_000 else 1.00)
    return min(current, prior)


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("--profit", type=float, default=71_000, help="expected net profit")
    p.add_argument("--other", type=float, default=0, help="other taxable income")
    p.add_argument("--prior-tax", type=float, default=11_400,
                   help="last year's total tax (Form 1040 'total tax' line)")
    p.add_argument("--prior-agi", type=float, default=96_000, help="last year's AGI")
    p.add_argument("--w2-wages", type=float, default=0,
                   help="W-2 Social Security / Medicare wages this year (caps SE SS tax)")
    p.add_argument("--withheld", type=float, default=0,
                   help="tax withheld from any W-2 job this year")
    a = p.parse_args()

    r = estimate(a.profit, a.other, a.w2_wages)
    print(f"Net business profit          ${r['profit']:>10,.0f}")
    print(f"Self-employment tax          ${r['se_tax']:>10,.0f}")
    if r["addl_medicare"] > 0:
        print(f"Additional Medicare Tax      ${r['addl_medicare']:>10,.0f}")
    print(f"  deductible half of SE tax  ${r['half_se']:>10,.0f}")
    print(f"Adjusted gross income        ${r['agi']:>10,.0f}")
    print(f"QBI deduction (20%)          ${r['qbi']:>10,.0f}")
    print(f"Taxable income               ${r['taxable']:>10,.0f}")
    print(f"Federal income tax           ${r['income_tax']:>10,.0f}")
    print(f"Total federal tax (est.)     ${r['total']:>10,.0f}")
    print(f"Effective rate on profit     {r['total'] / max(r['profit'], 1):>10.1%}")
    need = max(safe_harbor(r["total"], a.prior_tax, a.prior_agi) - a.withheld, 0)
    print(f"Safe-harbor payments needed  ${need:>10,.0f}  "
          f"(= ${need / 4:,.0f} per quarter)")
    print(f"Suggested set-aside          {min(r['total'] / max(r['profit'], 1) + 0.05, 0.5):>10.0%}"
          "  of each payment received (federal + ~5% for state)")


if __name__ == "__main__":
    main()
