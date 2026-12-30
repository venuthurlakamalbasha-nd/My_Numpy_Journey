# Sales Data Analysis

Analyses one year of sales for three products. The data is invented.

## Features
- Total and average sales
- Best and worst month
- Month-on-month comparison
- Threshold filter
- Product and quarter insights

## Run
```bash
python sales_data_analysis.py
```

## Output
```text
Total yearly sales: 2501
Average monthly sales: 208.42
Highest month: Nov (305)
Lowest month: Jun (163)

MONTH COMPARISON
Jan: 170
Feb: 168 (-2)
Mar: 195 (+27)
Apr: 187 (-8)
May: 207 (+20)
Jun: 163 (-44)
Jul: 167 (+4)
Aug: 201 (+34)
Sep: 218 (+17)
Oct: 275 (+57)
Nov: 305 (+30)
Dec: 245 (-60)

Months above 200: May, Aug, Sep, Oct, Nov, Dec

PRODUCT TOTALS
Laptop   1095  (43.8%)
Mobile    997  (39.9%)
Tablet    409  (16.4%)

BUSINESS INSIGHTS
- Best product: Laptop
- Weakest product: Tablet
- Best quarter: Q4 (825)
- 6 of 12 months crossed the threshold
- Biggest rise was in Oct (+57)
- Biggest fall was in Dec (-60)
```

## NumPy concepts used
Arrays, `axis`, aggregation, Boolean masks, `argmax`/`argmin`, `np.diff`, `reshape`.

## Ideas to extend
- Add a second year and compare
- Plot monthly totals with Matplotlib
