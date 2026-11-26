"""Campus canteen sales analysis: summary stats + charts."""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "canteen_sales.csv"
OUT = ROOT / "outputs"
OUT.mkdir(exist_ok=True)


def load() -> pd.DataFrame:
    df = pd.read_csv(DATA)
    df["datetime"] = pd.to_datetime(df["date"] + " " + df["time"])
    df["revenue"] = df["price"] * df["quantity"]
    df["hour"] = df["datetime"].dt.hour
    df["weekday"] = df["datetime"].dt.day_name()
    df["month"] = df["datetime"].dt.to_period("M").astype(str)
    return df.dropna().drop_duplicates()


def save_bar(series, title, xlabel, ylabel, filename, horizontal=False, color="#2a7de1"):
    fig, ax = plt.subplots(figsize=(9, 5))
    if horizontal:
        series.sort_values().plot.barh(ax=ax, color=color)
    else:
        series.plot.bar(ax=ax, color=color, rot=30)
    ax.set_title(title, fontsize=13, fontweight="bold")
    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)
    ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    fig.savefig(OUT / filename, dpi=150)
    plt.close(fig)


def main():
    df = load()
    daily = df.groupby("date")["revenue"].sum()
    top_items = df.groupby("item")["revenue"].sum().sort_values(ascending=False)
    qty_items = df.groupby("item")["quantity"].sum().sort_values(ascending=False)
    by_cat = df.groupby("category")["revenue"].sum().sort_values(ascending=False)
    by_hour = df.groupby("hour")["revenue"].sum()
    order = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"]
    by_day = df.groupby("weekday")["revenue"].mean().reindex(order)
    by_month = df.groupby("month")["revenue"].sum()
    pay = df.groupby("payment_method")["revenue"].sum()

    # ---- charts ----
    save_bar(top_items.head(10), "Top 10 Items by Revenue", "Revenue (Rs)", "", "top_items.png", horizontal=True)
    save_bar(by_cat, "Revenue by Category", "", "Revenue (Rs)", "revenue_by_category.png", color="#e1812a")
    save_bar(by_hour, "Revenue by Hour of Day (Peak Hours)", "Hour", "Revenue (Rs)", "revenue_by_hour.png", color="#2ca02c")
    save_bar(by_day, "Average Daily Revenue by Weekday", "", "Avg revenue (Rs)", "revenue_by_weekday.png", color="#9467bd")
    save_bar(by_month, "Monthly Revenue", "Month", "Revenue (Rs)", "monthly_revenue.png", color="#d62728")

    fig, ax = plt.subplots(figsize=(6, 6))
    pay.plot.pie(ax=ax, autopct="%1.1f%%", startangle=90)
    ax.set_ylabel("")
    ax.set_title("Payment Method Share", fontweight="bold")
    fig.tight_layout()
    fig.savefig(OUT / "payment_methods.png", dpi=150)
    plt.close(fig)

    fig, ax = plt.subplots(figsize=(11, 4.5))
    daily.index = pd.to_datetime(daily.index)
    ax.plot(daily.index, daily.values, color="#2a7de1", lw=1, alpha=0.5, label="Daily")
    ax.plot(daily.index, daily.rolling(7).mean(), color="#d62728", lw=2, label="7-day average")
    ax.set_title("Daily Revenue Trend", fontsize=13, fontweight="bold")
    ax.set_ylabel("Revenue (Rs)")
    ax.legend()
    ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    fig.savefig(OUT / "daily_trend.png", dpi=150)
    plt.close(fig)

    # ---- text summary ----
    lines = [
        "CAMPUS CANTEEN SALES - SUMMARY",
        "=" * 40,
        f"Period            : {df['date'].min()} to {df['date'].max()}",
        f"Total orders      : {df['order_id'].nunique():,}",
        f"Total revenue     : Rs {df['revenue'].sum():,.0f}",
        f"Avg order value   : Rs {df['revenue'].mean():,.2f}",
        f"Avg daily revenue : Rs {daily.mean():,.0f}",
        f"Best day          : {daily.idxmax().date()} (Rs {daily.max():,.0f})",
        f"Peak hour         : {by_hour.idxmax()}:00",
        f"Best weekday      : {by_day.idxmax()}",
        f"Top item (revenue): {top_items.index[0]}",
        f"Top item (units)  : {qty_items.index[0]} ({qty_items.iloc[0]:,} sold)",
        f"Top category      : {by_cat.index[0]} ({by_cat.iloc[0] / by_cat.sum():.0%} of revenue)",
        f"Top payment mode  : {pay.idxmax()} ({pay.max() / pay.sum():.0%})",
    ]
    report = "\n".join(lines)
    (OUT / "summary.txt").write_text(report)
    print(report)
    print(f"\nCharts saved in: {OUT}")


if __name__ == "__main__":
    main()
