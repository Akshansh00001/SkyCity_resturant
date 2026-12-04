# Executive Summary
## SkyCity Auckland Restaurants & Bars — Multi-Channel Dependency Analysis

### Purpose
This analysis examines how Auckland restaurant branches receive orders through In-Store, Uber Eats, DoorDash and Self-Delivery. It is designed to support evidence-based channel planning and identify aggregator exposure.

### Dataset at a glance
- **Restaurant records:** 1,696
- **Fields:** 30
- **Total monthly orders:** 2,019,134
- **Combined channel revenue (reported):** $77,739,306.80
- **Combined channel net profit (reported):** $7,866,306.13

### Main findings
| Channel | Orders | Share |
|---|---:|---:|
| In-Store | 371,391 | 18.39% |
| Uber Eats | 800,353 | 39.64% |
| DoorDash | 436,135 | 21.60% |
| Self-Delivery | 411,255 | 20.37% |

- Uber Eats is the largest single channel.
- Uber Eats and DoorDash together account for **61.24%** of all orders.
- West Auckland has the largest total order volume in this dataset (**552,503**).
- **0** restaurants meet the defined threshold of one aggregator representing at least 70% of delivery orders.

### Recommended actions
1. Monitor aggregator dependence at restaurant level and by subregion.
2. Strengthen owned ordering channels and repeat-customer relationships.
3. Compare channel mix by cuisine and business segment before making investment decisions.
4. Assess channel profitability as well as order volume.
5. Repeat the analysis monthly and introduce historical data before attempting reliable forecasting.

### Data-quality note
Channel order counts reconcile exactly to MonthlyOrders for all 1,696 records. The supplied delivery share fields UE_share, DD_share and SD_share sum to 100% of delivery orders, whereas InStoreShare is based on total orders. The dashboard recalculates all channel shares from order counts to provide a consistent denominator.

### Important limitations
This is a descriptive analysis of the supplied dataset, not a verified census of Auckland restaurants. A single snapshot cannot establish trends, seasonality or causal relationships. The 70% threshold is a project-defined screening rule, not an official regulatory standard.
