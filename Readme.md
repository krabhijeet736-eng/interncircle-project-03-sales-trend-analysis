### 3. Project 03 (`Project-03-Sales-Analysis/README.md`)

```markdown
# Project 03: Customer Churn / E-Commerce Sales Trend Analysis

**Intern:** Abhijeet Kumar Prajapati  
**Program:** Virtual Internship – Data Science & AI (InternCircle)  

## Objective
Conduct end-to-end business intelligence and sales trend analysis on an e-commerce dataset to identify top customer segments, quarterly revenue performance, and growth opportunities.

## Workflow & Implementation
1. **Feature Engineering & Date Extraction:** Computed order `Revenue` (`Quantity × Unit_Price`) and extracted `Month_Num`, `Month_Name`, and `Quarter` from order timestamps.
2. **Pivot Tables & Trend Calculations:**
   - Built a multi-dimensional pivot table summarizing total revenue across `Customer_Segment` and `Quarter`.
   - Calculated monthly revenue and Month-over-Month (`MoM_Growth_%`) percentage changes.
3. **Visualization:** Generated a monthly revenue trend line chart (`monthly_revenue_trend.png`).

## Actionable Business Recommendations
1. **Prioritize Retention in the Top Segment:** Focus loyalty rewards and personalized offers on the highest-revenue customer segment (`Consumer`) to maximize repeat purchases.
2. **Cross-Sell Top Categories:** Bundle high-performing `Electronics` items with complementary accessories during slower sales periods.
3. **Target Low-Growth Months:** Launch targeted promotional campaigns in months showing negative Month-over-Month (MoM) revenue dips to stabilize quarterly cash flow.

## How to Run
```bash
pip install pandas numpy matplotlib seaborn
python sales_trend_analysis.py