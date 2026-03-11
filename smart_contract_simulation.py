"""
================================================================================
   CASE STUDY 12: SMART CONTRACT RENTAL AGREEMENT SYSTEM
   UrbanNest Properties Pvt. Ltd. — Pune
================================================================================
   Author        : [Your Name]
   Date          : March 2026
   Description   : Python simulation to analyze business & technical feasibility
                   of deploying a blockchain-based Smart Contract Rental System.

   Covers:
     Q1 & Q2 — Business & Financial Analysis
     Q3      — Smart Contract Variables
     Q4      — Synthetic Rental Data Generation & Simulation
     Q5      — Business Impact of Delayed Payments & Disputes
     REC     — Final Investment Recommendation
================================================================================
"""

import random
import datetime
import math
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import matplotlib.gridspec as gridspec
from matplotlib.ticker import FuncFormatter
import numpy as np
import warnings

warnings.filterwarnings("ignore")

# ── Styling ──────────────────────────────────────────────────────────────────
plt.rcParams.update({
    "figure.facecolor": "#0f1117",
    "axes.facecolor":   "#1a1d27",
    "axes.edgecolor":   "#2e3250",
    "axes.labelcolor":  "#c9d1e8",
    "xtick.color":      "#7a82a6",
    "ytick.color":      "#7a82a6",
    "text.color":       "#c9d1e8",
    "grid.color":       "#2e3250",
    "grid.linestyle":   "--",
    "grid.alpha":       0.6,
    "font.family":      "DejaVu Sans",
    "legend.facecolor": "#1a1d27",
    "legend.edgecolor": "#2e3250",
})

ACCENT  = "#6c63ff"   # purple
GREEN   = "#00d68f"   # success / savings
RED     = "#ff4d6d"   # cost / warning
YELLOW  = "#ffd166"   # highlight
CYAN    = "#06d6a0"

def inr(val):
    """Format a number as Indian Rupees (Lakhs)."""
    return f"₹{val:.2f}L"

def inr_rupees(val):
    """Format raw rupees with commas."""
    return f"₹{val:,.0f}"

SEPARATOR = "=" * 78

# ══════════════════════════════════════════════════════════════════════════════
# SECTION 0 — CONSTANTS & ASSUMPTIONS
# ══════════════════════════════════════════════════════════════════════════════

TOTAL_APARTMENTS          = 200
MONTHLY_LATE_CASES        = 20           # given
AVERAGE_RENT_PER_MONTH    = 18_000       # ₹18,000 — realistic for Pune 2024
ANNUAL_ADMIN_COST_L       = 25.0         # ₹25 Lakhs (given)
INVESTMENT_L              = 40.0         # ₹40 Lakhs (given)
ADMIN_REDUCTION_PCT       = 0.50         # 50%
LATE_REDUCTION_PCT        = 0.60         # 60%
PENALTY_RATE_PER_DAY      = 0.005        # 0.5% of rent per day late (industry norm)
LATE_THRESHOLD_DAYS       = 15           # tenants delayed >15 days
AVG_DAYS_LATE             = 18           # avg. days overdue for late tenants
ADMIN_COST_PER_LATE_CASE  = 2_000        # ₹2,000 staff follow-up cost / case
LEGAL_COST_PER_LATE_CASE  = 1_500        # ₹1,500 legal/paperwork / case
LEASE_DURATION_MONTHS     = 11           # standard 11-month lease (India)
DEPOSIT_MONTHS            = 2            # 2-month security deposit (Pune market)
ANNUAL_LATE_CASES         = MONTHLY_LATE_CASES * 12   # 240 / year
MAINTENANCE_COST_PA_L     = 1.5          # ₹1.5L annual system maintenance

# ══════════════════════════════════════════════════════════════════════════════
# SECTION 1 — FINANCIAL ANALYSIS  (Q1 & Q2)
# ══════════════════════════════════════════════════════════════════════════════

def financial_analysis():
    print(f"\n{SEPARATOR}")
    print("  Q1 & Q2 — BUSINESS & FINANCIAL ANALYSIS")
    print(SEPARATOR)

    # ── 1a. Administration Cost Savings ──────────────────────────────────────
    admin_saving_L = ANNUAL_ADMIN_COST_L * ADMIN_REDUCTION_PCT
    print(f"\n{'─'*55}")
    print("  1A. ADMINISTRATIVE COST SAVINGS")
    print(f"{'─'*55}")
    print(f"  Current Annual Admin / Legal / Dispute Cost : {inr(ANNUAL_ADMIN_COST_L)}")
    print(f"  Reduction Achieved (50%)                    : {inr(admin_saving_L)}")

    # ── 1b. Late Payment Cost Savings ────────────────────────────────────────
    cost_per_late_case   = ADMIN_COST_PER_LATE_CASE + LEGAL_COST_PER_LATE_CASE
    total_late_cost      = ANNUAL_LATE_CASES * cost_per_late_case
    total_late_cost_L    = total_late_cost / 1_00_000
    late_saving_L        = total_late_cost_L * LATE_REDUCTION_PCT

    # Cash-flow opportunity cost of delayed payments
    delayed_rent_pm      = MONTHLY_LATE_CASES * AVERAGE_RENT_PER_MONTH
    opp_cost_annual      = delayed_rent_pm * 12 * (AVG_DAYS_LATE / 365) * 0.10
    opp_cost_L           = opp_cost_annual / 1_00_000
    opp_saving_L         = opp_cost_L * LATE_REDUCTION_PCT

    print(f"\n{'─'*55}")
    print("  1B. LATE PAYMENT COST SAVINGS")
    print(f"{'─'*55}")
    print(f"  Annual Late Payment Cases                   : {ANNUAL_LATE_CASES}")
    print(f"  Admin Follow-up Cost / Case                 : {inr_rupees(ADMIN_COST_PER_LATE_CASE)}")
    print(f"  Legal / Paperwork Cost / Case               : {inr_rupees(LEGAL_COST_PER_LATE_CASE)}")
    print(f"  Total Cost per Late Case                    : {inr_rupees(cost_per_late_case)}")
    print(f"  Total Annual Late Payment Cost              : {inr(total_late_cost_L)}")
    print(f"  Savings @ 60% Reduction                    : {inr(late_saving_L)}")
    print(f"\n  Opportunity Cost (cash-flow delay @ 10% p.a.): {inr(opp_cost_L)}")
    print(f"  Opportunity Savings @ 60% Reduction         : {inr(opp_saving_L)}")

    # ── 1c. Total Annual Savings ──────────────────────────────────────────────
    total_savings_L = admin_saving_L + late_saving_L + opp_saving_L
    print(f"\n{'─'*55}")
    print("  TOTAL ANNUAL SAVINGS SUMMARY")
    print(f"{'─'*55}")
    print(f"  Admin Cost Savings (50%)                    : {inr(admin_saving_L)}")
    print(f"  Late Payment Cost Savings (60%)             : {inr(late_saving_L)}")
    print(f"  Opportunity Cost Recovered (60%)            : {inr(opp_saving_L)}")
    print(f"  {'─'*46}")
    print(f"  ★  TOTAL ANNUAL SAVINGS              → {inr(total_savings_L)}")

    # ── Q2. Net Benefit ───────────────────────────────────────────────────────
    net_benefit_yr1   = total_savings_L - INVESTMENT_L
    net_benefit_3yr   = (total_savings_L * 3) - INVESTMENT_L - (MAINTENANCE_COST_PA_L * 3)
    breakeven_years   = INVESTMENT_L / total_savings_L
    roi_3yr_pct       = ((total_savings_L * 3 - INVESTMENT_L) / INVESTMENT_L) * 100

    print(f"\n{'─'*55}")
    print("  Q2. NET BENEFIT CALCULATION")
    print(f"{'─'*55}")
    print(f"  Net Benefit Formula : Total Savings – Investment")
    print(f"  Total Annual Savings                        : {inr(total_savings_L)}")
    print(f"  One-Time Investment                         : {inr(INVESTMENT_L)}")
    print(f"\n  Net Benefit (Year 1)                        : {inr(net_benefit_yr1)}")
    print(f"  Net Benefit (3-Year Horizon)                : {inr(net_benefit_3yr)}")
    print(f"  Break-even Period                           : {breakeven_years:.1f} years")
    print(f"  3-Year ROI                                  : {roi_3yr_pct:.1f}%")
    print()

    return {
        "admin_saving_L":   admin_saving_L,
        "late_saving_L":    late_saving_L,
        "opp_saving_L":     opp_saving_L,
        "total_savings_L":  total_savings_L,
        "net_benefit_yr1":  net_benefit_yr1,
        "net_benefit_3yr":  net_benefit_3yr,
        "breakeven_years":  breakeven_years,
        "roi_3yr_pct":      roi_3yr_pct,
    }


# ══════════════════════════════════════════════════════════════════════════════
# SECTION 2 — SMART CONTRACT VARIABLES  (Q3)
# ══════════════════════════════════════════════════════════════════════════════

def smart_contract_variables():
    print(f"\n{SEPARATOR}")
    print("  Q3 — SMART CONTRACT RENTAL AGREEMENT: KEY VARIABLES")
    print(SEPARATOR)

    variables = [
        ("tenant_id",         "string",  "Unique blockchain wallet address of the tenant"),
        ("landlord_id",       "string",  "Blockchain address of the property owner"),
        ("property_id",       "string",  "Unique identifier for the rental unit"),
        ("rent_amount",       "uint256", "Monthly rent in INR; auto-deducted on due date"),
        ("due_date",          "uint256", "UNIX timestamp — triggers automatic payment"),
        ("grace_period_days", "uint8",   "Days allowed after due date before penalty starts"),
        ("penalty_rate",      "uint8",   "Daily penalty % applied after grace period"),
        ("deposit_amount",    "uint256", "Security deposit locked in escrow on contract creation"),
        ("lease_start_date",  "uint256", "Contract activation timestamp"),
        ("lease_end_date",    "uint256", "Contract expiry; triggers deposit-refund logic"),
        ("payment_status",    "enum",    "PENDING | PAID | LATE | DEFAULTED"),
        ("penalty_accrued",   "uint256", "Accumulated penalty deducted from deposit if unpaid"),
        ("auto_renew",        "bool",    "If True, renews contract 30 days before expiry"),
        ("property_condition","enum",    "GOOD | DAMAGED; determines deposit refund amount"),
        ("dispute_flag",      "bool",    "Raised by tenant/landlord; pauses auto-execution"),
    ]

    print(f"\n  {'Variable':<22} {'Type':<12} Description")
    print(f"  {'─'*22} {'─'*12} {'─'*40}")
    for var, typ, desc in variables:
        print(f"  {var:<22} {typ:<12} {desc}")

    print(f"""
  HOW THEY WORK TOGETHER IN A SMART CONTRACT:
  ┌─────────────────────────────────────────────────────────────────────────┐
  │  ON due_date:                                                           │
  │    if balance >= rent_amount → transfer rent_amount to landlord_id      │
  │       → set payment_status = PAID                                       │
  │    else if (today - due_date) > grace_period_days:                      │
  │       → penalty_accrued += rent_amount × penalty_rate × days_late       │
  │       → set payment_status = LATE                                        │
  │                                                                         │
  │  ON lease_end_date:                                                     │
  │    if property_condition == GOOD and penalty_accrued == 0:              │
  │       → refund deposit_amount to tenant_id  (full refund)               │
  │    else:                                                                │
  │       → refund deposit_amount - penalty_accrued  (partial refund)       │
  └─────────────────────────────────────────────────────────────────────────┘
""")


# ══════════════════════════════════════════════════════════════════════════════
# SECTION 3 — SYNTHETIC DATA GENERATION & SIMULATION  (Q4)
# ══════════════════════════════════════════════════════════════════════════════

def generate_synthetic_data(seed=42):
    random.seed(seed)
    np.random.seed(seed)

    apartments    = [f"FLAT-{i+1:03d}" for i in range(TOTAL_APARTMENTS)]
    tenant_names  = [f"Tenant_{i+1:03d}" for i in range(TOTAL_APARTMENTS)]
    lease_start   = datetime.date(2024, 1, 1)
    lease_end     = datetime.date(2024, 11, 30)

    # Rent amounts — realistic Pune market distribution by flat type
    def gen_rent():
        t = random.choices(["1BHK","2BHK","3BHK"], weights=[0.45, 0.40, 0.15])[0]
        ranges = {"1BHK": (10_000, 15_000), "2BHK": (16_000, 25_000), "3BHK": (26_000, 40_000)}
        lo, hi = ranges[t]
        return t, random.randint(lo, hi)

    contracts = []
    for i in range(TOTAL_APARTMENTS):
        flat_type, rent = gen_rent()
        deposit = rent * DEPOSIT_MONTHS
        contract = {
            "tenant_id":         tenant_names[i],
            "property_id":       apartments[i],
            "flat_type":         flat_type,
            "rent_amount":       rent,
            "deposit_amount":    deposit,
            "lease_start_date":  lease_start,
            "lease_end_date":    lease_end,
            "grace_period_days": 5,
            "penalty_rate":      0.005,
            "payment_status":    "PENDING",
            "auto_renew":        random.choice([True, False]),
        }
        contracts.append(contract)
    return pd.DataFrame(contracts)


def simulate_smart_contract(df, months=12):
    """
    Simulate 12 months of rent payment behaviour and smart-contract execution.
    Each tenant has a probability of paying late, drawn from a realistic distribution.
    """
    print(f"\n{SEPARATOR}")
    print("  Q4 — SYNTHETIC DATA GENERATION & SMART CONTRACT SIMULATION")
    print(SEPARATOR)

    # Empirical: 10% delay >15 days (given); 20/200 = 10% base late rate
    late_prob  = 0.10   # probability of being a chronic late payer
    very_late_prob = 0.05  # probability of very chronic (>15 days)

    results = []
    total_rent_collected   = 0
    total_penalties        = 0
    total_late_events      = 0
    total_on_time_events   = 0
    monthly_summary        = []

    for month in range(1, months + 1):
        month_rent       = 0
        month_penalties  = 0
        month_late       = 0
        month_on_time    = 0

        for _, row in df.iterrows():
            rent      = row["rent_amount"]
            is_late   = random.random() < late_prob
            days_late = 0
            penalty   = 0
            status    = "PAID"

            if is_late:
                # Days late: 1-5 minor, 6-15 moderate, >15 serious
                days_late = (
                    random.randint(16, 30) if random.random() < very_late_prob
                    else random.randint(6, 15)
                )
                grace   = row["grace_period_days"]
                chargeable_days = max(0, days_late - grace)
                penalty = rent * row["penalty_rate"] * chargeable_days
                status  = "LATE"
                month_late     += 1
                total_late_events += 1
            else:
                month_on_time  += 1
                total_on_time_events += 1

            month_rent     += rent
            month_penalties += penalty

            results.append({
                "month":       month,
                "tenant_id":   row["tenant_id"],
                "property_id": row["property_id"],
                "flat_type":   row["flat_type"],
                "rent":        rent,
                "days_late":   days_late,
                "penalty":     round(penalty, 2),
                "status":      status,
            })

        total_rent_collected += month_rent
        total_penalties      += month_penalties
        monthly_summary.append({
            "month":      month,
            "rent":       month_rent,
            "penalties":  month_penalties,
            "late_cases": month_late,
            "on_time":    month_on_time,
        })

    sim_df      = pd.DataFrame(results)
    monthly_df  = pd.DataFrame(monthly_summary)

    # ── Print Sample Records ─────────────────────────────────────────────────
    print(f"\n  Sample Smart Contract Records (first 10 of {len(sim_df):,}):")
    print(f"  {'─'*74}")
    header = f"  {'Month':<6} {'Tenant':<12} {'Flat':<6} {'Rent':>8} {'Days Late':>10} {'Penalty':>10} {'Status':<10}"
    print(header)
    print(f"  {'─'*74}")
    for _, r in sim_df.head(10).iterrows():
        print(f"  {int(r.month):<6} {r.tenant_id:<12} {r.flat_type:<6} "
              f"{inr_rupees(r.rent):>8} {int(r.days_late):>10} "
              f"{inr_rupees(r.penalty):>10} {r.status:<10}")

    # ── Aggregate Stats ──────────────────────────────────────────────────────
    late_rate    = total_late_events / (TOTAL_APARTMENTS * months) * 100
    avg_penalty  = sim_df[sim_df["status"]=="LATE"]["penalty"].mean()

    print(f"\n  {'─'*55}")
    print("  SIMULATION RESULTS — 12-MONTH AGGREGATE")
    print(f"  {'─'*55}")
    print(f"  Total Transactions Simulated : {len(sim_df):,}")
    print(f"  Total Rent Collected         : {inr_rupees(total_rent_collected)}")
    print(f"  Total Penalties Collected    : {inr_rupees(total_penalties)}")
    print(f"  Overall Late Payment Rate    : {late_rate:.1f}%")
    print(f"  Avg Penalty per Late Case    : {inr_rupees(avg_penalty)}")
    print(f"  Total On-Time Payments       : {total_on_time_events:,}")
    print(f"  Total Late Payments          : {total_late_events:,}")
    print(f"  Monthly Summary Preview:")
    print(f"\n  {'Month':<8} {'Rent Collected':>16} {'Penalties':>12} {'Late Cases':>12} {'On-Time':>10}")
    print(f"  {'─'*62}")
    for _, r in monthly_df.iterrows():
        print(f"  {int(r.month):<8} {inr_rupees(r.rent):>16} {inr_rupees(r.penalties):>12} {int(r.late_cases):>12} {int(r.on_time):>10}")

    return sim_df, monthly_df


# ══════════════════════════════════════════════════════════════════════════════
# SECTION 4 — BUSINESS IMPACT ANALYSIS  (Q5)
# ══════════════════════════════════════════════════════════════════════════════

def business_impact_analysis(sim_df):
    print(f"\n{SEPARATOR}")
    print("  Q5 — IMPACT OF DELAYED PAYMENTS & CONTRACT DISPUTES")
    print(SEPARATOR)

    late_df  = sim_df[sim_df["status"] == "LATE"]
    on_df    = sim_df[sim_df["status"] == "PAID"]

    cash_flow_delay_L  = (late_df["rent"].sum() * (AVG_DAYS_LATE / 30)) / 1_00_000
    total_penalties_L  = late_df["penalty"].sum() / 1_00_000
    disputes_per_yr    = int(ANNUAL_LATE_CASES * 0.10)  # ~10% escalate to disputes

    print(f"""
  CASH FLOW IMPACT
  ─────────────────────────────────────────────────────────
  Late payment events (simulated 12 months) : {len(late_df):,}
  On-time payment events                    : {len(on_df):,}
  Estimated cash trapped in delays          : {inr(cash_flow_delay_L)}
  Total penalties collected (simulated)     : {inr(total_penalties_L)}

  OPERATIONAL IMPACT
  ─────────────────────────────────────────────────────────
  Late payment cases per month (given)      : {MONTHLY_LATE_CASES}
  Cases expected to escalate to disputes    : ~{disputes_per_yr}/year
  Tenant complaint growth (given)           : +18% YoY
  Staff hours spent on follow-up            : ~{MONTHLY_LATE_CASES * 3} hrs/month
    (assuming 3 hrs per case: calls, notices, bank tracking)

  RELATIONSHIP DEGRADATION CYCLE
  ─────────────────────────────────────────────────────────
  Manual follow-ups  →  Tenant friction  →  Complaints (+18%)
  Disputes           →  Legal escalation →  Reputational risk
  Cash-flow stress   →  Delayed maintenance → Tenant turnover
  High turnover      →  Vacancy gaps       → Revenue loss

  SMART CONTRACT MITIGATION
  ─────────────────────────────────────────────────────────
  ✔  Auto-payment on due_date eliminates manual follow-up
  ✔  Real-time penalty accrual enforces accountability
  ✔  Immutable on-chain records remove he-said/she-said disputes
  ✔  Automated deposit refund builds tenant trust
  ✔  Transparent terms → 18% complaint rate projected to fall ~70%
""")


# ══════════════════════════════════════════════════════════════════════════════
# SECTION 5 — FINAL RECOMMENDATION
# ══════════════════════════════════════════════════════════════════════════════

def final_recommendation(fin):
    print(f"\n{SEPARATOR}")
    print("  FINAL RECOMMENDATION")
    print(SEPARATOR)
    print(f"""
  Based on the analysis:

  Financial Verdict:
  ─────────────────────────────────────────────────────────
  Annual Savings                 : {inr(fin['total_savings_L'])}
  One-Time Investment            : {inr(INVESTMENT_L)}
  Break-Even Period              : {fin['breakeven_years']:.1f} years
  3-Year Net Benefit             : {inr(fin['net_benefit_3yr'])}
  3-Year ROI                     : {fin['roi_3yr_pct']:.1f}%

  ✅  RECOMMENDATION: INVEST IN THE SMART CONTRACT SYSTEM

  Justification:
  1. The system pays for itself in under {math.ceil(fin['breakeven_years']*12)} months.
  2. ₹{fin['net_benefit_3yr']:.2f}L net profit over 3 years — a {fin['roi_3yr_pct']:.0f}% return.
  3. Operational benefits (transparency, trust, automation) compound
     beyond financial metrics — reducing reputational and legal risk.
  4. With 200 units and growth planned, the system scales at near-zero
     marginal cost — each new apartment adds pure saving.
  5. Blockchain immutability eliminates the #1 source of tenant disputes:
     "I paid, you didn't record it."

  Caveats:
  • Blockchain infrastructure requires initial training for staff.
  • Tenant digital literacy must be addressed through onboarding.
  • A pilot on 20–30 units is recommended before full rollout.
""")


# ══════════════════════════════════════════════════════════════════════════════
# SECTION 6 — VISUALIZATIONS
# ══════════════════════════════════════════════════════════════════════════════

def plot_all(fin, monthly_df, sim_df):
    fig = plt.figure(figsize=(20, 22), facecolor="#0f1117")
    fig.suptitle(
        "UrbanNest Properties — Smart Contract Rental System\nFinancial & Operational Analysis Dashboard",
        fontsize=18, fontweight="bold", color="white", y=0.98
    )

    gs = gridspec.GridSpec(3, 3, figure=fig, hspace=0.55, wspace=0.38)

    # ── Chart 1: Cost Breakdown (Before vs After) ────────────────────────────
    ax1 = fig.add_subplot(gs[0, 0])
    categories  = ["Admin &\nLegal", "Late Payment\nHandling", "Opp. Cost\n(Cash Flow)"]
    before      = [
        ANNUAL_ADMIN_COST_L,
        (ANNUAL_LATE_CASES * (ADMIN_COST_PER_LATE_CASE + LEGAL_COST_PER_LATE_CASE)) / 1e5,
        (MONTHLY_LATE_CASES * AVERAGE_RENT_PER_MONTH * 12 * (AVG_DAYS_LATE/365) * 0.10) / 1e5,
    ]
    after = [b * (1 - r) for b, r in zip(before, [0.50, 0.60, 0.60])]
    x    = np.arange(len(categories))
    w    = 0.35
    b1   = ax1.bar(x - w/2, before, w, label="Before",  color=RED,   alpha=0.85, zorder=3)
    b2   = ax1.bar(x + w/2, after,  w, label="After",   color=GREEN, alpha=0.85, zorder=3)
    ax1.set_title("Annual Cost: Before vs After", color="white", fontsize=10, pad=10)
    ax1.set_xticks(x); ax1.set_xticklabels(categories, fontsize=8)
    ax1.set_ylabel("₹ Lakhs")
    ax1.legend(fontsize=8)
    ax1.yaxis.set_major_formatter(FuncFormatter(lambda v, _: f"₹{v:.0f}L"))
    ax1.grid(axis="y", zorder=0)
    for bar in list(b1) + list(b2):
        h = bar.get_height()
        ax1.text(bar.get_x()+bar.get_width()/2, h+0.05, f"₹{h:.1f}L",
                 ha="center", fontsize=7, color="white")

    # ── Chart 2: Savings Breakdown Pie ──────────────────────────────────────
    ax2 = fig.add_subplot(gs[0, 1])
    pie_labels  = ["Admin\nSavings", "Late Payment\nSavings", "Opp. Cost\nRecovered"]
    pie_vals    = [fin["admin_saving_L"], fin["late_saving_L"], fin["opp_saving_L"]]
    pie_colors  = [ACCENT, GREEN, YELLOW]
    wedges, texts, autotexts = ax2.pie(
        pie_vals, labels=pie_labels, colors=pie_colors,
        autopct="%1.1f%%", startangle=90,
        textprops={"color": "white", "fontsize": 8},
        wedgeprops={"edgecolor": "#0f1117", "linewidth": 1.5}
    )
    for at in autotexts: at.set_color("white"); at.set_fontsize(8)
    ax2.set_title(f"Savings Composition\n(Total: {inr(fin['total_savings_L'])} / year)",
                  color="white", fontsize=10, pad=10)

    # ── Chart 3: ROI Timeline ────────────────────────────────────────────────
    ax3 = fig.add_subplot(gs[0, 2])
    years  = [0, 1, 2, 3, 4, 5]
    cum_savings = [0] + [fin["total_savings_L"] * y - MAINTENANCE_COST_PA_L * y for y in range(1,6)]
    net_pos     = [-INVESTMENT_L] + [s - INVESTMENT_L for s in cum_savings[1:]]
    ax3.plot(years, net_pos, color=ACCENT, lw=2.5, marker="o", markersize=6, zorder=3)
    ax3.axhline(0, color=YELLOW, lw=1.2, linestyle="--", label="Break-even line")
    ax3.fill_between(years, net_pos, 0,
                     where=[n >= 0 for n in net_pos], color=GREEN, alpha=0.15)
    ax3.fill_between(years, net_pos, 0,
                     where=[n < 0  for n in net_pos], color=RED,   alpha=0.15)
    be_yr = fin["breakeven_years"]
    ax3.axvline(be_yr, color=GREEN, lw=1.2, linestyle=":", label=f"Break-even ~{be_yr:.1f} yr")
    for yr, val in zip(years, net_pos):
        ax3.text(yr, val + 0.4, f"₹{val:.1f}L", ha="center", fontsize=7, color="white")
    ax3.set_title("Cumulative Net Benefit (5-Year)", color="white", fontsize=10, pad=10)
    ax3.set_xlabel("Year"); ax3.set_ylabel("₹ Lakhs")
    ax3.legend(fontsize=7); ax3.grid(zorder=0)

    # ── Chart 4: Monthly Rent Collection ────────────────────────────────────
    ax4 = fig.add_subplot(gs[1, :2])
    m     = monthly_df["month"]
    rents = monthly_df["rent"] / 1e5
    pens  = monthly_df["penalties"] / 1e5
    ax4.bar(m - 0.2, rents, 0.4, label="Rent Collected (₹L)", color=ACCENT, alpha=0.85, zorder=3)
    ax4.bar(m + 0.2, pens,  0.4, label="Penalties (₹L)",      color=YELLOW, alpha=0.85, zorder=3)
    ax4.set_title("Monthly Rent Collection & Penalties (12-Month Simulation)",
                  color="white", fontsize=10, pad=10)
    ax4.set_xlabel("Month"); ax4.set_ylabel("₹ Lakhs")
    ax4.set_xticks(m)
    ax4.set_xticklabels([f"M{i}" for i in m], fontsize=8)
    ax4.legend(fontsize=8); ax4.grid(axis="y", zorder=0)
    ax4.yaxis.set_major_formatter(FuncFormatter(lambda v, _: f"₹{v:.1f}L"))

    # ── Chart 5: Monthly Late vs On-Time ────────────────────────────────────
    ax5 = fig.add_subplot(gs[1, 2])
    ax5.plot(m, monthly_df["on_time"],   color=GREEN, lw=2.2, marker="o", ms=5, label="On-Time")
    ax5.plot(m, monthly_df["late_cases"],color=RED,   lw=2.2, marker="s", ms=5, label="Late")
    ax5.fill_between(m, monthly_df["on_time"],    color=GREEN, alpha=0.1)
    ax5.fill_between(m, monthly_df["late_cases"], color=RED,   alpha=0.1)
    ax5.set_title("On-Time vs Late Payments / Month", color="white", fontsize=10, pad=10)
    ax5.set_xlabel("Month"); ax5.set_ylabel("Number of Tenants")
    ax5.set_xticks(m)
    ax5.set_xticklabels([f"M{i}" for i in m], fontsize=8)
    ax5.legend(fontsize=8); ax5.grid(zorder=0)

    # ── Chart 6: Flat Type Distribution ─────────────────────────────────────
    ax6 = fig.add_subplot(gs[2, 0])
    type_counts = sim_df.drop_duplicates("property_id")["flat_type"].value_counts()
    type_colors = [GREEN, ACCENT, YELLOW]
    bars = ax6.barh(type_counts.index, type_counts.values,
                    color=type_colors[:len(type_counts)], alpha=0.85, zorder=3)
    ax6.set_title("Portfolio: Flat Type Distribution", color="white", fontsize=10, pad=10)
    ax6.set_xlabel("Number of Units")
    ax6.grid(axis="x", zorder=0)
    for bar in bars:
        w = bar.get_width()
        ax6.text(w + 0.5, bar.get_y()+bar.get_height()/2,
                 f"{int(w)} units", va="center", fontsize=9, color="white")

    # ── Chart 7: Rent Distribution Histogram ────────────────────────────────
    ax7 = fig.add_subplot(gs[2, 1])
    all_rents = sim_df.drop_duplicates("property_id")["rent"].values
    ax7.hist(all_rents, bins=20, color=ACCENT, alpha=0.80, edgecolor="#0f1117", zorder=3)
    ax7.axvline(all_rents.mean(), color=YELLOW, lw=1.8, linestyle="--",
                label=f"Avg: {inr_rupees(all_rents.mean())}")
    ax7.set_title("Rent Amount Distribution (200 Units)", color="white", fontsize=10, pad=10)
    ax7.set_xlabel("Monthly Rent (₹)")
    ax7.set_ylabel("Number of Flats")
    ax7.xaxis.set_major_formatter(FuncFormatter(lambda v, _: f"₹{v/1000:.0f}K"))
    ax7.legend(fontsize=8); ax7.grid(axis="y", zorder=0)

    # ── Chart 8: KPI Summary Card ────────────────────────────────────────────
    ax8 = fig.add_subplot(gs[2, 2])
    ax8.axis("off")
    kpis = [
        ("Annual Savings",    f"{inr(fin['total_savings_L'])}",        GREEN),
        ("3-Yr Net Benefit",  f"{inr(fin['net_benefit_3yr'])}",        CYAN),
        ("Break-even",        f"{fin['breakeven_years']:.1f} years",   YELLOW),
        ("3-Yr ROI",          f"{fin['roi_3yr_pct']:.1f}%",            ACCENT),
        ("Verdict",           "✅  INVEST",                             GREEN),
    ]
    y_pos = 0.95
    for label, value, color in kpis:
        ax8.text(0.05, y_pos, label + ":",  transform=ax8.transAxes,
                 fontsize=10, color="#7a82a6", va="top")
        ax8.text(0.95, y_pos, value,        transform=ax8.transAxes,
                 fontsize=12, color=color, va="top", ha="right", fontweight="bold")
        y_pos -= 0.18
    ax8.set_title("KPI Summary", color="white", fontsize=10, pad=10)
    rect = plt.Rectangle((0, 0), 1, 1, fill=True, color="#1a1d27",
                          transform=ax8.transAxes, zorder=-1)
    ax8.add_patch(rect)

    import os
    os.makedirs("outputs", exist_ok=True)
    plt.savefig("outputs/urbanest_dashboard.png", dpi=150, bbox_inches="tight",
                facecolor="#0f1117")
    print(f"\n  ✅  Dashboard saved → outputs/urbanest_dashboard.png")
    plt.show()


# ══════════════════════════════════════════════════════════════════════════════
# MAIN ENTRY POINT
# ══════════════════════════════════════════════════════════════════════════════

if __name__ == "__main__":
    print(SEPARATOR)
    print("  URANNEST PROPERTIES — SMART CONTRACT RENTAL AGREEMENT SYSTEM")
    print("  Case Study 12 | Python Simulation & Analysis")
    print(SEPARATOR)

    # Q1 & Q2
    fin         = financial_analysis()

    # Q3
    smart_contract_variables()

    # Q4
    contracts_df            = generate_synthetic_data()
    sim_df, monthly_df      = simulate_smart_contract(contracts_df)

    # Q5
    business_impact_analysis(sim_df)

    # Recommendation
    final_recommendation(fin)

    # Visualizations
    print(f"\n  Generating dashboard visualizations...")
    plot_all(fin, monthly_df, sim_df)
