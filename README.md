# What can a renting family in Lahore do to cut its electricity bill?

A small data project using 13 months of my own family's electricity use (June 2025 to June 2026).

## Why I did this

My family rents a home in Lahore, and our electricity bill is one of our biggest worries in summer. As tenants we cannot easily install solar panels or insulate the building, so I wanted to know what we could change ourselves, at no cost, and how much it would save.

## What I found

**1. Our use jumps in hot months.** From November to March we used 135 to 175 units a month, except in January. In the hottest months we used 540 to 930.

![Monthly electricity use](monthly_units.png)

**2. The jump comes once the average temperature passes about 28 °C.** The correlation between temperature and units is 0.75. It is not a straight line: use stays low and then rises sharply, probably when we switch on the air conditioners.

![Electricity use and temperature](units_vs_temperature.png)

**3. Warm weather costs us about Rs 172,000 a year** (July 2025 to June 2026), compared with our normal use of 161 units a month. The total bill for that year was Rs 296,077.

**4. Two free changes could save about 9 to 14% of the yearly bill.**

| Change | Saving per year | Share of bill |
|---|---|---|
| Set the ACs 2 °C higher | Rs 16,500 | 5.6% |
| Run them 10 hours a day instead of 12 | Rs 22,900 | 7.7% |
| Both | Rs 36,700 | 12.4% |

The table assumes that 80% of our extra warm-weather use is air conditioning. Between 60% and 90%, the saving from doing both is Rs 27,500 to Rs 41,300.

## What I am not sure about

- **The AC share is my estimate.** The bill shows only the total, so fans and the fridge are mixed in. A plug-in or clamp meter would settle this.
- **The 6% saving per degree is a published upper figure** from India's Bureau of Energy Efficiency, not a measurement from our home.
- **I treated every AC hour as equal.** In reality a hot afternoon hour uses more than a cool night hour.
- **January 2026 does not fit.** We used 370 units, about double the months around it. It was also the coldest month (10.6 °C on average), so electric heating is possible, but I have not confirmed it.
- **This is one home and 13 months,** so the results may not apply to other families.

## How to run it

```
python -m pip install pandas matplotlib
python step1_chart.py
python step2_temperature.py
python step3_savings.py
```

| File | What it does |
|---|---|
| `lahore_home_electricity.csv` | Month, units and bill, typed from our electricity bill |
| `step1_chart.py` | Draws the monthly use |
| `step2_temperature.py` | Downloads Lahore's temperatures and compares them with our use |
| `step3_savings.py` | Estimates the savings |

## Sources

- Electricity: our own bill, with all names and account numbers removed
- Temperature: [Open-Meteo](https://open-meteo.com/) historical weather data
- Saving per degree: [Bureau of Energy Efficiency, India](https://beeindia.gov.in/en/node/39406)

## About

By Hassan Yousaf, BSc Mechanical Engineering, UET Lahore. I used an AI assistant to help write the code and this page. The data and the question are my own, and I ran and checked each step.
