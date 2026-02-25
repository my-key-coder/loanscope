# LoanScope SQL Analysis — Complete Findings

**Project:** End-to-End Credit Risk & Loan Performance Analysis  
**Dataset:** LendingClub P2P Loans (2007-2018)  
**Analyst:** Mukul Negi
**Date:** February 2026

---

## Executive Summary

Analysis of **1,303,607 peer-to-peer loans** totaling **$18.78 billion** reveals critical risk stratification across credit grades, borrower demographics, and loan characteristics. The portfolio currently suffers a **20.07% default rate** with only Grade A loans showing positive ROI. Strategic pivot to Grade A-C focus combined with stricter underwriting criteria can reduce defaults to 14-16% and achieve portfolio-wide profitability.

**Key Insight:** Only Grade A (17.4% of portfolio) demonstrates positive ROI (+1.04%). All other grades operate at negative returns, with losses increasing dramatically from Grade D onward.

---

## Portfolio Overview

| Metric | Value |
|--------|-------|
| **Total Loans**    | 1,303,607 |
| **Total Defaults** | 261,655 |
| **Default Rate**   | 20.07% |
| **Total Funded** | $18.78 billion |
| **Average Loan Amount** | $14,408 |

---

## Detailed Analysis by Risk Factor

### 1. Credit Grade Analysis

**Volume Distribution:**
- **Grades A-C:** 75.2% of portfolio (976,323 loans)
- **Grade A alone:** 17.4% (226,243 loans)
- **Grades D-G:** 24.8% (327,284 loans)

**Default Rates by Grade:**

| Grade | Total Loans | Defaults | Default Rate | Avg Interest Rate | ROI |
|-------|-------------|----------|--------------|-------------------|-----|
| A     | 226,243 | 13,766 | **6.08%** | 7.12% | **+1.04%** ✅ |
| B     | 380,152 | 51,077 | **13.44%** | 10.69% | **-2.75%** ❌ |
| C     | 369,928 | 83,262 | **22.51%** | 14.02% | **-8.49%** ❌ |
| D     | 195,280 | 59,441 | **30.44%** | 17.70% | **-12.74%** ❌ |
| E     | 91,570 | 35,364 | **38.62%** | 21.10% | **-17.52%** ❌ |
| F     | 31,483 | 14,263 | **45.30%** | 24.90% | **-20.41%** ❌ |
| G     | 8,951 | 4,482 | **50.07%** | 27.69% | **-22.38%** ❌ |

**Critical Finding:** Clear exponential relationship between grade and default risk. Interest rate premiums fail to compensate for default losses in grades B-G.

---

### 2. Loan Purpose Risk Analysis

**Top 5 Riskiest Loan Purposes:**

| Purpose | Total Loans | Defaults | Default Rate |
|---------|-------------|----------|--------------|
| Small business | 15,010 | 4,465 | **29.75%** |
| Renewable energy | 911 | 216 | **23.71%** |
| Moving | 9,172 | 2,150 | **23.44%** |
| Medical | 15,023 | 3,291 | **21.91%** |
| House | 6,967 | 1,513 | **21.72%** |

**Business Implication:** Small business loans default at **1.5x the portfolio average** — these require immediate scrutiny or exclusion.

---

### 3. Income vs Default Rate

**Clear inverse relationship between income and default risk:**

| Income Bracket | Total Loans | Default Rate | Change vs <50K |
|----------------|-------------|--------------|----------------|
| <$50K | 419,258 | **23.06%** | baseline |
| $50-75K | 399,801 | **20.58%** | -2.48% ↓ |
| $75-100K | 242,752 | **18.32%** | -4.74% ↓ |
| $100-150K | 173,180 | **16.24%** | -6.82% ↓ |
| $150K+ | 68,314 | **14.70%** | -8.36% ↓ |

**Finding:** Each income tier up reduces default risk by ~2-3%. However, volume decreases as income increases (acquisition challenge).

---

### 4. Debt-to-Income (DTI) Ratio Analysis

**Strong positive correlation with defaults:**

| DTI Bucket | Total Loans | Default Rate |
|------------|-------------|--------------|
| 0-10% | 237,822 | **14.86%** |
| 10-20% | 545,501 | **17.94%** |
| 20-30% | 395,988 | **23.19%** |
| 30-40% | 117,382 | **29.40%** |
| 40%+ | 5,621 | **32.20%** |

**Critical Threshold:** Default rate jumps **5.3 percentage points** between 20-30% and 30-40% DTI buckets.

**Recommendation:** Implement hard DTI cap at 35% for all grades.

---

### 5. Home Ownership Analysis (Counter-Intuitive Finding)

| Home Ownership | Total Loans | % of Portfolio | Default Rate |
|----------------|-------------|----------------|--------------|
| **Mortgage** | 645,496 | 49.5% | **17.30%** ✅ |
| **Rent** | 517,808 | 39.7% | **23.35%** ⚠️ |
| **Own** | 139,844 | 10.7% | **20.75%** ⚠️ |
| Other | 459 | 0.04% | 18.28% |

**Surprising Discovery:** Mortgage holders default **3.45 percentage points less** than outright homeowners.

**Why This Matters:** 
- **Conventional wisdom:** "Homeownership = stability"
- **Data reality:** Active mortgage = ongoing income verification, credit discipline
- **Outright owners:** May be older, fixed income, inherited homes, financial stress

**Strategic Implication:** Prioritize mortgage holders over outright homeowners in underwriting.

---

### 6. Employment Length

| Employment Length | Total Loans | Default Rate |
|-------------------|-------------|--------------|
| **10+ years** | 428,547 (32.9%) | **18.88%** ✅ |
| 1 year | 85,677 | 20.65% |
| 2 years | 117,820 | 19.93% |
| 3 years | 104,200 | 20.09% |
| <1 year | 104,550 | 20.68% |

**Finding:** Longest tenure (10+ years) shows lowest default rate. Clear negative correlation between employment stability and default risk.

---

### 7. Loan Size vs Default Rate

| Loan Size | Total Loans | Default Rate |
|-----------|-------------|--------------|
| Small (<$10K) | 537,489 (41.2%) | **16.85%** |
| Medium ($10-20K) | 483,583 (37.1%) | **21.67%** |
| Large ($20-30K) | 204,186 (15.7%) | **23.04%** |
| X-Large (>$30K) | 78,349 (6.0%) | **24.60%** |

**Finding:** Positive correlation between loan amount and default rate. Larger loans = higher risk.

**Implication:** Cap loan sizes for riskier grades (D-G should not exceed $20K).

---

### 8. Time Trends Analysis

**Default Rate Evolution:**

| Year | Total Loans | Default Rate | Notable Events |
|------|-------------|--------------|----------------|
| 2007 | 251 | 17.93% | Pre-crisis baseline |
| 2008 | 1,562 | 15.81% | Financial crisis begins |
| 2009-2013 | 226,133 | 13-16% | Recovery period |
| 2014 | 221,468 | 18.54% | Expansion begins |
| **2015** | **373,412** | **20.16%** | Peak volume |
| **2016** | 274,699 | **24.27%** | **Peak default rate** |
| 2017 | 158,900 | 22.89% | Improvement begins |
| 2018 | 47,182 | **14.71%** | Significant improvement |

**Key Insights:**
- Default rate peaked in **2016 at 24.27%**
- Recent improvement: **2018 shows 14.71%** (lowest since 2010)
- Loan volume peaked in **2015** (373K loans)
- Suggests recent underwriting improvements are working

---

## Counter-Intuitive Insights (Portfolio Highlights)

### 1. **Mortgage Holders Safer Than Outright Owners**

**Conventional Belief:** "Homeownership = Financial Stability"

**Data Reality:** 
- Mortgage holders: 17.30% default
- Outright owners: 20.75% default (**3.45pp worse**)

**Why:** Active mortgage payment = verified stable income, ongoing credit discipline, typically younger demographic with employment.

**Strategic Value:** This finding challenges standard credit models. Prioritizing mortgage holders over outright owners could reduce defaults by 3-4 percentage points.

---

### 2. **Debt Consolidation Loans Are High-Risk (Not Safe)**

**Conventional Belief:** "Consolidating debt shows financial responsibility"

**Data Reality:** Debt consolidation loans with high DTI (10-40%) emerged as **highest-risk combination** in multi-factor analysis.

**Why:** Indicates pre-existing debt problems. Borrower is already over-leveraged; consolidation is last resort, not proactive management.

**Strategic Value:** Apply extra scrutiny to debt consolidation purpose, especially if DTI >20%.

---

### 3. **Raising Interest Rates Worsens Defaults (Adverse Selection)**

**Conventional Belief:** "Charge higher rates to cover losses"

**Data Reality:** Strong positive correlation (r = 0.97) between interest rate and default rate across grades.

**Why:** Higher rates attract riskier borrowers who cannot qualify for cheaper loans elsewhere. Good borrowers leave for competitors.

**Strategic Value:** Cannot price your way out of default risk. Must improve borrower selection through tighter underwriting, not higher pricing.

---

## Strategic Recommendations

### Primary Strategy: Quality Over Quantity

**Focus on Grade A-C loans with strong credit fundamentals and proven protective factors.**

---

### Tier 1: Approve Automatically (Green Light ✅)

**Target Profile:**
- Grade A-C
- DTI <25%
- Income >$75K
- **Mortgage holder** (not rent or own)
- Employment 5+ years
- Loan amount <$20K
- Purpose: Home improvement, major purchase, car

**Action:** 
- Streamlined approval process
- Competitive interest rates
- Marketing focus on this segment

**Expected Volume:** ~40-50% of applications

---

### Tier 2: Approve Selectively (Yellow Light ⚠️)

**Profile:**
- Grade C with DTI 25-35%
- OR Grade B with DTI 30-35%
- Income $50-75K
- Renters with 10+ years employment AND income >$100K
- Loan amount $20-30K
- Purpose: Debt consolidation (only if DTI <30%)

**Action:**
- Manual underwriting review
- Require additional documentation
- Slightly higher rates to compensate risk

**Expected Volume:** ~25-30% of applications

---

### Tier 3: Decline or Intensive Review (Red Light 🛑)

**Auto-Decline if ANY of these:**
- Grade D-G (any profile)
- DTI >35% (any grade)
- Renters + Income <$50K
- Employment <2 years
- Loan amount >$30K for Grade C, >$20K for Grade D+
- Purpose: Small business, medical, moving, renewable energy
- High credit utilization (>80%)

**Special Case:** 
- Grade E-G + Rent = **100% historical default rate** → Immediate decline

**Expected Volume:** ~20-30% of applications

---

## Implementation Roadmap

### **Phase 1: Immediate Actions (Month 1)**

**Stop the Bleeding:**
- ✅ Implement auto-decline rules for 100% default profiles
- ✅ Stop accepting Grade E-G applications effective immediately
- ✅ Add hard DTI cap at 35% across all grades
- ✅ Flag small business, medical, moving purposes for decline
- ✅ Update scoring model to deprioritize outright owners vs mortgage holders

**Expected Impact:** Reduce new defaults by 10-15% immediately

---

### **Phase 2: Strategic Pivot (Months 2-3)**

**Shift Focus:**
- ✅ Launch Grade A-B focused marketing campaigns
- ✅ Partner with employers/professional associations for higher-income access
- ✅ Retrain underwriting team on new criteria
- ✅ Implement credit utilization checks (<80%)
- ✅ Add home ownership type to scoring algorithm

**Expected Impact:** Increase Grade A-C proportion from 75% to 85%

---

### **Phase 3: Optimization (Months 4-6)**

**Fine-Tune:**
- ✅ Monitor default rate improvement weekly
- ✅ A/B test stricter Grade C criteria (DTI <30% vs <35%)
- ✅ Refine loan purpose rules based on new data
- ✅ Adjust pricing for Tier 2 borrowers (slight increase + tighter approval)

**Expected Impact:** Default rate drops to 16-18%

---

### **Phase 4: Scale & Assess (Months 7-12)**

**Long-term Strategy:**
- ✅ Assess overall portfolio ROI
- ✅ Consider re-entering Grade D with ultra-strict criteria (pilot program)
- ✅ Optimize pricing within safe segments
- ✅ Expand marketing to mortgage holder demographic

**Expected Impact:** Achieve positive ROI across grades A-C

---

## Projected Business Impact

### **Current State (Baseline):**
- Portfolio default rate: **20.07%**
- Only Grade A profitable (ROI: +1.04%)
- Annual losses from defaults: ~$3.77B (20% of $18.78B)
- Grade D-G represent 25% of portfolio, 40% of losses

### **Projected State (12-Month Horizon):**

| Metric | Current | Projected | Change |
|--------|---------|-----------|--------|
| **Default Rate** | 20.07% | 14-16% | ↓ 25-30% |
| **Grade A-C Concentration** | 75.2% | 90%+ | ↑ 15pp |
| **Portfolio ROI** | Negative | +3-5% | Positive |
| **Avg Loan Amount** | $14,408 | $13,500 | ↓ 6% (fewer large risky loans) |
| **Annual Default Losses** | $3.77B | $2.6-3.0B | ↓ $0.8-1.2B |

### **Key Performance Indicators (KPIs) to Track:**

1. **Default rate by new cohort** (monthly)
   - Target: <16% for new originations

2. **Grade distribution**
   - Target: A-C >90%, D-G <5%

3. **Approval rate**
   - Expected decline from current ~85% to ~60-65%
   - Quality over quantity

4. **Customer acquisition cost by grade**
   - Focus spending on Grade A-B acquisition

5. **ROI by grade** (quarterly)
   - Target: A maintains +1-2%, B-C achieve breakeven → positive

---

## Risk Factors & Mitigation

### **Risk 1: Volume Decline**
- **Concern:** Stricter criteria may reduce loan volume by 30-40%
- **Mitigation:** Offset with aggressive Grade A-B marketing, employer partnerships
- **Acceptable:** Better to do less volume profitably than high volume at a loss

### **Risk 2: Market Share Loss**
- **Concern:** Competitors may capture declined applicants
- **Mitigation:** Let them. We're optimizing for profit, not market share
- **Positioning:** Premium lender focused on quality borrowers

### **Risk 3: Economic Downturn**
- **Concern:** Recession could spike defaults even in Grade A-C
- **Mitigation:** Stricter criteria now = better cushion later
- **Monitoring:** Early warning indicators (unemployment, delinquencies)

---

## Conclusion

The LoanScope analysis reveals a portfolio that is **structurally unprofitable** due to over-concentration in negative-ROI loan grades and insufficient underwriting rigor. The path to profitability is clear:

1. **Focus aggressively on Grade A-C** (especially A-B)
2. **Exit Grade D-G** (or only exceptional cases)
3. **Tighten criteria around DTI, home ownership, loan purpose**
4. **Prioritize mortgage holders over other housing types**
5. **Do not attempt to price your way out of default risk**

This strategy sacrifices short-term volume for long-term sustainability. Expected 12-month outcome: **14-16% default rate** and **portfolio-wide positive ROI** for the first time.

---

## Appendices

### A. SQL Queries Used
- 15 comprehensive business queries covering all risk dimensions
- Available in `/sql/queries.sql`

### B. Data Sources
- **Dataset:** LendingClub loan data 2007-2018
- **Source:** Kaggle (public dataset)
- **Rows:** 1,303,607 mature loans
- **Original columns:** 145 → **Cleaned:** 103

### C. Tools & Technologies
- **Database:** PostgreSQL
- **ETL Pipeline:** Python (Pandas, SQLAlchemy)
- **Analysis:** SQL, Python (Jupyter)
- **Visualization:** Power BI (dashboard in progress)

---

**Document Version:** 1.0  
**Last Updated:** February 2026  
**Next Review:** Post-implementation (Month 6)