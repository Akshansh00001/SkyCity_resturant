# Multi-Channel Ordering Patterns and Aggregator Dependency in Auckland Hospitality
## Research Paper / Exploratory Data Analysis

**Prepared for:** Unified Mentor project  
**Dataset:** SkyCity Auckland Restaurants & Bars  
**Records:** 1,696 restaurant records | **Fields:** 30  
**Scope:** Descriptive analysis of In-Store, Uber Eats, DoorDash and Self-Delivery orders.

## 1. Executive overview
This project evaluates ordering-channel mix across Auckland restaurant branches, geographic subregions, cuisine types and business segments. It quantifies order contribution, examines aggregator exposure and introduces a transparent channel-diversification score. The supplied dataset contains 2,019,134 monthly orders across 1,696 restaurant records. Uber Eats is the largest channel at 39.64% of all orders, followed by DoorDash (21.60%), Self-Delivery (20.37%) and In-Store (18.39%). Third-party aggregators together account for 61.24% of total orders.

## 2. Business problem and objectives
Restaurant operators need visibility into channel contribution, regional preferences, cuisine/segment differences and reliance on third-party platforms. The analysis addresses:
- Total order volume and market share by channel.
- Channel mix by subregion, cuisine and segment.
- Restaurant-level aggregator dependency and diversification.
- Data validation and transparent KPI definitions.

## 3. Dataset and methodology
The CSV contains 1,696 rows and 30 columns. It includes restaurant identifiers and descriptors, monthly orders, channel-specific orders and revenue, cost/profit measures, delivery attributes and supplied share fields.

**Order share calculation:** for channel *c*, market share = total orders in channel *c* / sum of orders across all four channels. This common denominator is used throughout the dashboard.

**Aggregator dependence:** (Uber Eats orders + DoorDash orders) / all delivery orders, where delivery orders include Uber Eats, DoorDash and Self-Delivery.

**Single-aggregator threshold:** maximum(Uber Eats orders, DoorDash orders) / all delivery orders ≥ 70%.

**Diversification score:** calculate HHI = sum of squared four-channel restaurant order shares. Score = (1 − HHI) / (1 − 0.25) × 100, clipped to 0–100. A score closer to 100 indicates a more evenly distributed order mix. This is a constructed descriptive index, not an externally validated risk standard.

## 4. Data validation
- Missing values: 0.
- Duplicate RestaurantID values: 0.
- Channel order totals reconcile exactly to MonthlyOrders for 1,696 of 1,696 rows.
- UE_share + DD_share + SD_share equals 100% for 1,696 rows.
- The four supplied share columns do **not** share a common denominator: InStoreShare is a total-order share, while UE_share, DD_share and SD_share sum to 100% of delivery orders. Therefore, adding all four supplied columns is not a valid 100% channel-mix check. The dashboard recalculates all four channel shares from order counts.

## 5. Results

### 5.1 Overall channel contribution
| Channel | Orders | Share of all orders |
|---|---:|---:|
| In-Store | 371,391 | 18.39% |
| Uber Eats | 800,353 | 39.64% |
| DoorDash | 436,135 | 21.60% |
| Self-Delivery | 411,255 | 20.37% |
| **Total** | **2,019,134** | **100.00%** |

Uber Eats is the largest single ordering channel. Third-party aggregators represent 61.24% of all orders and 0.75% of delivery orders. In-Store accounts for 18.39% of all transactions.

### 5.2 Geographic patterns
Subregion order volumes:
| Subregion      |   Total |
|:---------------|--------:|
| West Auckland  |  552503 |
| South Auckland |  529249 |
| CBD            |  473976 |
| North Shore    |  463406 |

West Auckland has the highest total volume in this dataset (552,503), followed by South Auckland (529,249), CBD (473,976) and North Shore (463,406). These are absolute volumes and should be interpreted alongside the number of restaurant records in each subregion.

### 5.3 Cuisine and segment patterns
Cuisine and segment channel mixes are explored interactively in the Streamlit dashboard. Raw order counts are provided so stakeholders can compare both volume and share. Cuisine/segment differences are descriptive and do not establish that cuisine or segment causes a channel preference.

### 5.4 Dependency risk
Using the defined 70% single-aggregator-of-delivery threshold, 0 restaurants meet the high-risk single-aggregator condition. 1,319 restaurants have combined Uber Eats + DoorDash share of at least 70% of delivery orders. The observed maximum single-aggregator delivery share is 60.1%. This indicates no restaurant crosses the specified single-platform threshold in this dataset, but it does not mean aggregator exposure is absent: the market-wide aggregator contribution remains substantial.

### 5.5 Revenue and profit context
Combined channel revenue is $77,739,306.80; combined reported channel net profit is $7,866,306.13. These financial fields are dataset-reported outputs. The project does not independently audit the underlying accounting assumptions, commission treatment or cost allocation.

## 6. Strategic recommendations
1. **Monitor aggregator concentration:** track aggregator share at restaurant and portfolio levels monthly, rather than relying only on market averages.
2. **Protect owned channels:** test loyalty, direct ordering and customer-retention initiatives that encourage repeat orders through restaurant-controlled channels.
3. **Use regional segmentation:** compare each subregion's channel mix with its own restaurant count and order base before allocating marketing or delivery resources.
4. **Tailor cuisine/segment decisions:** use cuisine and segment dashboards to identify outliers, then validate operational reasons with restaurant-level interviews.
5. **Evaluate profitability alongside volume:** high order volume does not automatically imply high net profit. Compare reported channel profits and confirm cost/commission assumptions before changing channel investment.
6. **Set a practical benchmark:** establish a baseline for each restaurant, then review changes over time. Avoid treating the 70% flag or diversification score as a universal industry standard without business validation.

## 7. Limitations
- The dataset is a supplied snapshot; no time series is available to validate month-over-month trends or forecast future orders.
- No independent source is provided to verify the representativeness of the sample or its coverage of the Auckland hospitality market.
- The GrowthFactor field is not used to forecast orders because a forecast horizon, historical series and validation period are not supplied.
- The share fields have different denominators, as described in the data-validation section.
- No causal conclusions can be drawn from descriptive group comparisons.
- Financial metrics are accepted as supplied and are not an audit.

## 8. Conclusion
The dataset shows that delivery aggregators are central to ordering activity, with Uber Eats the largest channel and third-party aggregators collectively contributing 61.24% of all orders. The dashboard provides restaurant operators with comparable channel shares, geographic and cuisine/segment views, and transparent dependency indicators. The strongest next step is to repeat this analysis across multiple months and combine order mix with validated channel-level margins and customer-retention measures.

---
*Prepared as an exploratory analytics deliverable. All findings are calculated from the supplied CSV; recommendations are analytical suggestions, not causal claims.*
