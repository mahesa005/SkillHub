"""Render the original example gallery (synthetic data) into ../assets/examples/.
Run:  python scripts/render_examples.py
These are ORIGINAL charts built with swd_charts.py to show the target look; the numbers are made up."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
import swd_charts as swd

out = os.path.join(os.path.dirname(__file__), "..", "assets", "examples")
os.makedirs(out, exist_ok=True)
months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]

# 1. line_focus: action title, focus line, end labels, markers on 2 points, annotation
received = [160, 184, 241, 149, 180, 161, 132, 202, 160, 139, 149, 177]
processed = [160, 184, 237, 148, 181, 150, 123, 156, 126, 104, 124, 140]
f = swd.line_focus(months, {"Received": received, "Processed": processed}, focus="Processed",
                   title="Please approve the hire of 2 FTEs to backfill those who quit last year",
                   subtitle="Ticket volume over time, number of tickets",
                   source="Data source: example dashboard (synthetic data) | As of 12/31",
                   mark_points={"Received": [11], "Processed": [11]},
                   annotations=[(4, 181, "2 employees quit in May; we fell behind\nas volume rose in Aug", 0.8, 70)],
                   ylim=(0, 300))
swd.save(f, f"{out}/01_line_focus.png")

# 2. hbar_focus sorted, accent on 2 bars
f = swd.hbar_focus(["Demonstration of results", "Content expertise", "Local knowledge", "National reputation",
                    "Affordability of services", "Previous work together", "Colleague recommendation"],
                   [67, 55, 41, 33, 27, 22, 14], highlight="Demonstration of results", value_fmt="{:.0f}%",
                   title="Demonstrating results is the most important factor when selecting a provider",
                   subtitle="% selecting attribute (up to 3 allowed)", source="Source: example survey (synthetic), N = 300")
swd.save(f, f"{out}/02_hbar_focus.png")

# 3. paired bars (pie replacement for pre/post)
f = swd.paired_bars(["Bored", "Not great", "OK", "Kind of\ninterested", "Excited"], [11, 12, 40, 25, 12], [12, 6, 14, 30, 38],
                    highlight=["Kind of\ninterested", "Excited"], before_label="BEFORE program", after_label="AFTER program",
                    title="Pilot program was a success: after it, 68% of kids were interested or excited",
                    subtitle="How do you feel about science?", source="Based on survey of 100 students (synthetic), 100% response")
swd.save(f, f"{out}/03_paired_bars.png")

# 4. slopegraph with highlight
f = swd.slopegraph(["Peers", "Culture", "Work environment", "Leadership", "Career development", "Rewards & recognition", "Perf. management"],
                   [85, 80, 76, 59, 49, 41, 33], [91, 96, 75, 62, 45, 42, 33], highlight="Career development",
                   title="Career development is the only category that declined", subtitle="Percent favorable by survey category",
                   source="Source: example employee survey (synthetic)")
swd.save(f, f"{out}/04_slopegraph.png")

# 5. waterfall
f = swd.waterfall([("Beginning HC\n1/1", 100, "total"), ("Hires", 30, "delta"), ("Transfers in", 8, "delta"),
                   ("Transfers out", -12, "delta"), ("Exits", -10, "delta"), ("Ending HC\n12/31", None, "total")],
                  title="Aggressive hiring grew headcount 16% over the year",
                  subtitle="2014 headcount math", source="Source: example HRIS (synthetic)")
swd.save(f, f"{out}/05_waterfall.png")

# 6. stacked100 Likert
f = swd.stacked100_hbar(["Survey item A", "Survey item B", "Survey item C", "Survey item D"],
                        {"Strongly disagree": [5, 8, 12, 20], "Disagree": [8, 12, 15, 25], "Neutral": [15, 20, 18, 20],
                         "Agree": [37, 35, 30, 20], "Strongly agree": [35, 25, 25, 15]},
                        title="Item A is rated highest; dissatisfaction is greatest for item D",
                        source="Source: example team survey (synthetic)")
swd.save(f, f"{out}/06_stacked100_likert.png")

# 7. scatter with quadrant label
import numpy as np
rng = np.random.default_rng(3)
miles = rng.uniform(300, 4000, 28); cost = 1.4 + 0.00018 * (miles - 2000) ** 2 / 1000 + rng.normal(0, 0.15, 28)
mask = cost > 1.8
f = swd.scatter_focus(miles, cost, highlight_mask=mask, avg_y=cost.mean(), xlabel="Miles driven per month", ylabel="Cost per mile",
                      title="Cost per mile is above average at low and very high mileage",
                      subtitle="Cost per mile by miles driven", quadrant_labels={"tl": "Above-average cost"},
                      source="Source: example fleet data (synthetic)")
swd.save(f, f"{out}/07_scatter_focus.png")

# 8. big number
f = swd.big_number("68%", "of kids expressed interest in science after the program, up from 44% before",
                   sub="Survey of 100 students, 100% response rate", title="Pilot program was a success")
swd.save(f, f"{out}/08_big_number.png")

# 9. heatmap table
f = swd.heatmap_table(["Category 1", "Category 2", "Category 3", "Category 4", "Category 5", "Category 6"], ["A", "B", "C"],
                      [[15, 22, 42], [40, 36, 20], [35, 17, 34], [30, 29, 26], [55, 30, 58], [11, 25, 49]],
                      title="Category 5 leads on A and C; Category 6 trails on A", highlight_cells=[(4, 0), (4, 2), (5, 0)])
swd.save(f, f"{out}/09_heatmap_table.png")

# 10. small multiples
yrs = [2010, 2011, 2012, 2013, 2014, 2015]
f = swd.small_multiples(yrs, {"Health": [38, 40, 45, 48, 52, 58], "Education": [60, 57, 54, 50, 47, 45],
                              "Human services": [35, 36, 34, 36, 35, 37], "Arts & culture": [22, 21, 20, 23, 20, 19]},
                        ncols=2, title="Funding shifted toward health and away from education",
                        subtitle="% of funders supporting each type (identical axes)", source="Source: example funder survey (synthetic)")
swd.save(f, f"{out}/10_small_multiples.png")

# 11. forecast line
sales = [60, 64, 69, 74, 81, 88, 95, 108, 119, 131, 144, 158]
f = swd.line_focus([str(y) for y in range(2006, 2018)], {"Sales ($B)": sales}, focus="Sales ($B)", forecast_from=8,
                   title="Sales are forecast to keep growing about 10% a year", subtitle="Sales over time, $ billions",
                   mark_points={"Sales ($B)": [8, 9, 10, 11]}, source="Source: example sales dashboard (synthetic). Forecast assumes 10% annual growth.")
swd.save(f, f"{out}/11_forecast_line.png")
print("rendered to", os.path.abspath(out))
