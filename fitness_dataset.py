from pathlib import Path

import pandas as pd


dates = pd.date_range(start="2026-06-01", periods=21, freq="D")

df = pd.DataFrame(
    {
        "Date": dates,
        "Weight": [
            98.1,
            97.9,
            98.0,
            97.7,
            97.6,
            97.6,
            97.4,
            97.5,
            97.2,
            97.1,
            97.1,
            96.9,
            97.0,
            96.8,
            96.6,
            96.6,
            96.4,
            96.5,
            96.3,
            96.1,
            96.0,
        ],
        "Calories": [
            2400,
            2350,
            2380,
            2320,
            2300,
            2450,
            2360,
            2330,
            2310,
            2290,
            2370,
            2340,
            2280,
            2260,
            2320,
            2300,
            2270,
            2250,
            2290,
            2240,
            2220,
        ],
        "Protein": [
            170,
            175,
            168,
            180,
            172,
            165,
            178,
            174,
            176,
            182,
            169,
            177,
            181,
            173,
            179,
            184,
            176,
            180,
            185,
            178,
            182,
        ],
        "Steps": [
            8200,
            9100,
            7600,
            10400,
            9800,
            6500,
            11200,
            8700,
            9300,
            10100,
            7800,
            9600,
            10800,
            7200,
            9900,
            11500,
            8800,
            10200,
            9700,
            8400,
            11000,
        ],
        "SleepHours": [
            7.2,
            6.8,
            7.5,
            7.0,
            6.5,
            8.0,
            7.3,
            6.9,
            7.1,
            7.4,
            6.7,
            7.6,
            7.8,
            6.4,
            7.0,
            7.5,
            6.9,
            7.2,
            7.7,
            6.8,
            7.4,
        ],
        "Training": [
            "Strength",
            "Cardio",
            "Rest",
            "Strength",
            "Cardio",
            "Rest",
            "Strength",
            "Mobility",
            "Cardio",
            "Strength",
            "Rest",
            "Cardio",
            "Strength",
            "Rest",
            "Mobility",
            "Strength",
            "Cardio",
            "Rest",
            "Strength",
            "Mobility",
            "Cardio",
        ],
    }
)

print(df)

# Q1: Weight trend analysis
chart_path = Path("outputs") / "weight_trend.png"
chart_path.parent.mkdir(exist_ok=True)

try:
    import matplotlib.pyplot as plt

    plt.figure(figsize=(10, 5))
    plt.plot(df["Date"], df["Weight"], marker="o", linewidth=2)
    plt.title("21-Day Weight Trend")
    plt.xlabel("Date")
    plt.ylabel("Weight (kg)")
    plt.grid(True, alpha=0.3)
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig(chart_path)
    plt.show()
except ImportError:
    from PIL import Image, ImageDraw, ImageFont

    width, height = 1000, 520
    margin_left, margin_right = 90, 50
    margin_top, margin_bottom = 70, 95
    plot_width = width - margin_left - margin_right
    plot_height = height - margin_top - margin_bottom

    image = Image.new("RGB", (width, height), "white")
    draw = ImageDraw.Draw(image)
    font = ImageFont.load_default()

    min_weight = df["Weight"].min() - 0.2
    max_weight = df["Weight"].max() + 0.2

    points = []
    for index, weight in enumerate(df["Weight"]):
        x = margin_left + (index / (len(df) - 1)) * plot_width
        y = margin_top + ((max_weight - weight) / (max_weight - min_weight)) * plot_height
        points.append((x, y))

    draw.text((width // 2 - 70, 25), "21-Day Weight Trend", fill="black", font=font)
    draw.text((width // 2 - 20, height - 35), "Date", fill="black", font=font)
    draw.text((15, height // 2), "Weight (kg)", fill="black", font=font)

    draw.line((margin_left, margin_top, margin_left, margin_top + plot_height), fill="black", width=2)
    draw.line(
        (margin_left, margin_top + plot_height, margin_left + plot_width, margin_top + plot_height),
        fill="black",
        width=2,
    )

    for tick in range(6):
        weight = min_weight + tick * (max_weight - min_weight) / 5
        y = margin_top + ((max_weight - weight) / (max_weight - min_weight)) * plot_height
        draw.line((margin_left - 5, y, margin_left, y), fill="black")
        draw.text((margin_left - 55, y - 7), f"{weight:.1f}", fill="black", font=font)

    for index in [0, 5, 10, 15, 20]:
        x = margin_left + (index / (len(df) - 1)) * plot_width
        label = df["Date"].iloc[index].strftime("%b %d")
        draw.line((x, margin_top + plot_height, x, margin_top + plot_height + 5), fill="black")
        draw.text((x - 18, margin_top + plot_height + 12), label, fill="black", font=font)

    draw.line(points, fill="#1f77b4", width=4)
    for x, y in points:
        draw.ellipse((x - 4, y - 4, x + 4, y + 4), fill="#1f77b4")

    image.save(chart_path)

total_weight_change = df["Weight"].iloc[-1] - df["Weight"].iloc[0]

print("\nQ1: Weight Trend Analysis")
print(f"Line chart saved to: {chart_path}")
print(
    f"The chart shows a steady downward weight trend over 21 days, "
    f"from {df['Weight'].iloc[0]:.1f} kg to {df['Weight'].iloc[-1]:.1f} kg. "
    f"Overall, weight changed by {total_weight_change:.1f} kg, indicating gradual progress."
)

# Q2: Compare training types
training_types = ["Strength", "Cardio", "Rest"]
comparison_columns = ["Calories", "Protein", "Steps", "SleepHours"]
q2_df = df[df["Training"].isin(training_types)]

training_averages = (
    q2_df.groupby("Training")[comparison_columns]
    .mean()
    .reindex(training_types)
    .round(1)
)

print("\nQ2: Average Values by Training Type")
print(training_averages)

q2_chart_path = Path("outputs") / "training_type_comparison.png"

try:
    import matplotlib.pyplot as plt

    fig, axes = plt.subplots(2, 2, figsize=(11, 7))
    axes = axes.flatten()

    for axis, column in zip(axes, comparison_columns):
        training_averages[column].plot(kind="bar", ax=axis, color=["#4c78a8", "#f58518", "#54a24b"])
        axis.set_title(f"Average {column} by Training Type")
        axis.set_xlabel("Training Type")
        axis.set_ylabel(column)
        axis.tick_params(axis="x", rotation=0)
        axis.grid(axis="y", alpha=0.3)

    plt.tight_layout()
    plt.savefig(q2_chart_path)
    plt.show()
except ImportError:
    from PIL import Image, ImageDraw, ImageFont

    width, height = 1100, 760
    image = Image.new("RGB", (width, height), "white")
    draw = ImageDraw.Draw(image)
    font = ImageFont.load_default()
    colors = ["#4c78a8", "#f58518", "#54a24b"]

    panels = [
        (45, 65, 510, 330, "Calories"),
        (590, 65, 1055, 330, "Protein"),
        (45, 420, 510, 685, "Steps"),
        (590, 420, 1055, 685, "SleepHours"),
    ]

    draw.text((430, 25), "Training Type Comparison", fill="black", font=font)

    for left, top, right, bottom, column in panels:
        values = training_averages[column]
        max_value = values.max() * 1.15
        chart_left = left + 60
        chart_right = right - 25
        chart_top = top + 35
        chart_bottom = bottom - 45
        chart_height = chart_bottom - chart_top
        bar_width = 65
        gap = 55

        draw.text((left + 130, top), f"Average {column}", fill="black", font=font)
        draw.line((chart_left, chart_top, chart_left, chart_bottom), fill="black", width=2)
        draw.line((chart_left, chart_bottom, chart_right, chart_bottom), fill="black", width=2)

        for index, training_type in enumerate(training_types):
            value = values.loc[training_type]
            x1 = chart_left + 35 + index * (bar_width + gap)
            x2 = x1 + bar_width
            bar_height = (value / max_value) * chart_height
            y1 = chart_bottom - bar_height

            draw.rectangle((x1, y1, x2, chart_bottom), fill=colors[index])
            draw.text((x1 + 8, y1 - 15), f"{value:.1f}", fill="black", font=font)
            draw.text((x1 - 2, chart_bottom + 12), training_type, fill="black", font=font)

    image.save(q2_chart_path)

print(f"Bar chart saved to: {q2_chart_path}")

highest_calories = training_averages["Calories"].idxmax()
highest_protein = training_averages["Protein"].idxmax()
highest_steps = training_averages["Steps"].idxmax()
highest_sleep = training_averages["SleepHours"].idxmax()

print("\nQ2: Findings")
print(
    f"{highest_calories} days have the highest average calories. "
    f"{highest_protein} days have the highest average protein intake. "
    f"{highest_steps} days have the highest average steps, while "
    f"{highest_sleep} days have the highest average sleep. "
    "Overall, the table and bar chart make it easier to compare how daily habits differ "
    "across Strength, Cardio, and Rest days."
)

# Q3: Correlation analysis
correlation_columns = ["Weight", "Calories", "Protein", "Steps", "SleepHours"]
correlation_matrix = df[correlation_columns].corr().round(2)

print("\nQ3: Correlation Matrix")
print(correlation_matrix)

q3_chart_path = Path("outputs") / "correlation_heatmap.png"

try:
    import matplotlib.pyplot as plt

    fig, axis = plt.subplots(figsize=(8, 6))
    heatmap = axis.imshow(correlation_matrix, cmap="coolwarm", vmin=-1, vmax=1)
    axis.set_title("Correlation Heatmap")
    axis.set_xticks(range(len(correlation_columns)))
    axis.set_yticks(range(len(correlation_columns)))
    axis.set_xticklabels(correlation_columns, rotation=45, ha="right")
    axis.set_yticklabels(correlation_columns)

    for row_index, row_name in enumerate(correlation_columns):
        for column_index, column_name in enumerate(correlation_columns):
            value = correlation_matrix.loc[row_name, column_name]
            text_color = "white" if abs(value) > 0.55 else "black"
            axis.text(column_index, row_index, f"{value:.2f}", ha="center", va="center", color=text_color)

    fig.colorbar(heatmap, ax=axis, label="Correlation")
    plt.tight_layout()
    plt.savefig(q3_chart_path)
    plt.show()
except ImportError:
    from PIL import Image, ImageDraw, ImageFont

    width, height = 850, 760
    cell_size = 95
    left = 220
    top = 120
    image = Image.new("RGB", (width, height), "white")
    draw = ImageDraw.Draw(image)
    font = ImageFont.load_default()

    def correlation_color(value):
        if value < 0:
            intensity = int(255 * abs(value))
            return (255 - intensity // 3, 255 - intensity // 2, 255)

        intensity = int(255 * value)
        return (255, 255 - intensity // 2, 255 - intensity // 3)

    draw.text((360, 35), "Correlation Heatmap", fill="black", font=font)

    for index, column in enumerate(correlation_columns):
        x = left + index * cell_size
        draw.text((x + 12, top - 30), column, fill="black", font=font)
        y = top + index * cell_size
        draw.text((55, y + 38), column, fill="black", font=font)

    for row_index, row_name in enumerate(correlation_columns):
        for column_index, column_name in enumerate(correlation_columns):
            value = correlation_matrix.loc[row_name, column_name]
            x1 = left + column_index * cell_size
            y1 = top + row_index * cell_size
            x2 = x1 + cell_size
            y2 = y1 + cell_size
            draw.rectangle((x1, y1, x2, y2), fill=correlation_color(value), outline="white")
            draw.text((x1 + 34, y1 + 40), f"{value:.2f}", fill="black", font=font)

    image.save(q3_chart_path)

print(f"Heatmap saved to: {q3_chart_path}")

correlation_pairs = (
    correlation_matrix.where(
        pd.DataFrame(
            [[row != column for column in correlation_columns] for row in correlation_columns],
            index=correlation_columns,
            columns=correlation_columns,
        )
    )
    .stack()
    .reset_index()
)
correlation_pairs.columns = ["Variable1", "Variable2", "Correlation"]
correlation_pairs["AbsCorrelation"] = correlation_pairs["Correlation"].abs()
strongest_relationships = (
    correlation_pairs.sort_values("AbsCorrelation", ascending=False)
    .drop_duplicates(subset="AbsCorrelation")
    .head(3)
)

print("\nQ3: Findings")
for _, row in strongest_relationships.iterrows():
    direction = "positive" if row["Correlation"] > 0 else "negative"
    print(
        f"{row['Variable1']} and {row['Variable2']} have a {direction} relationship "
        f"(correlation = {row['Correlation']:.2f})."
    )

print("\nQ3: Limitations")
print(
    "This analysis only uses 21 days of data, so the results are sensitive to small changes. "
    "Correlation does not prove cause and effect. Weight also changes over time because of many "
    "factors not shown here, such as hydration, sodium, stress, and measurement timing."
)

# Q4: Lowest-weight period characteristics
q4_columns = ["Weight", "Calories", "Protein", "Steps", "SleepHours"]
first_7_days = df.head(7)
final_7_days = df.tail(7)

period_comparison = pd.DataFrame(
    {
        "First 7 Days": first_7_days[q4_columns].mean(),
        "Final 7 Days": final_7_days[q4_columns].mean(),
    }
).T.round(1)
period_comparison.loc["Difference"] = (
    period_comparison.loc["Final 7 Days"] - period_comparison.loc["First 7 Days"]
).round(1)

print("\nQ4: First 7 Days vs Final 7 Days")
print(period_comparison)

q4_chart_path = Path("outputs") / "lowest_weight_period_comparison.png"

try:
    import matplotlib.pyplot as plt

    chart_data = period_comparison.loc[["First 7 Days", "Final 7 Days"]]
    fig, axes = plt.subplots(2, 3, figsize=(13, 7))
    axes = axes.flatten()

    for axis, column in zip(axes, q4_columns):
        chart_data[column].plot(kind="bar", ax=axis, color=["#4c78a8", "#e45756"])
        axis.set_title(f"Average {column}")
        axis.set_xlabel("Period")
        axis.set_ylabel(column)
        axis.tick_params(axis="x", rotation=0)
        axis.grid(axis="y", alpha=0.3)

    axes[-1].axis("off")
    plt.suptitle("Lowest-Weight Period: First 7 Days vs Final 7 Days")
    plt.tight_layout()
    plt.savefig(q4_chart_path)
    plt.show()
except ImportError:
    from PIL import Image, ImageDraw, ImageFont

    chart_data = period_comparison.loc[["First 7 Days", "Final 7 Days"]]
    width, height = 1200, 780
    image = Image.new("RGB", (width, height), "white")
    draw = ImageDraw.Draw(image)
    font = ImageFont.load_default()
    colors = ["#4c78a8", "#e45756"]

    panels = [
        (40, 75, 375, 330, "Weight"),
        (430, 75, 765, 330, "Calories"),
        (820, 75, 1155, 330, "Protein"),
        (230, 425, 565, 680, "Steps"),
        (650, 425, 985, 680, "SleepHours"),
    ]

    draw.text((430, 30), "Lowest-Weight Period: First 7 Days vs Final 7 Days", fill="black", font=font)

    for left, top, right, bottom, column in panels:
        values = chart_data[column]
        max_value = values.max() * 1.15
        chart_left = left + 55
        chart_right = right - 25
        chart_top = top + 40
        chart_bottom = bottom - 50
        chart_height = chart_bottom - chart_top
        bar_width = 70

        draw.text((left + 115, top), f"Average {column}", fill="black", font=font)
        draw.line((chart_left, chart_top, chart_left, chart_bottom), fill="black", width=2)
        draw.line((chart_left, chart_bottom, chart_right, chart_bottom), fill="black", width=2)

        for index, period in enumerate(["First 7 Days", "Final 7 Days"]):
            value = values.loc[period]
            x1 = chart_left + 40 + index * 120
            x2 = x1 + bar_width
            bar_height = (value / max_value) * chart_height
            y1 = chart_bottom - bar_height

            draw.rectangle((x1, y1, x2, chart_bottom), fill=colors[index])
            draw.text((x1 + 13, y1 - 15), f"{value:.1f}", fill="black", font=font)
            label = "First 7" if index == 0 else "Final 7"
            draw.text((x1 + 8, chart_bottom + 12), label, fill="black", font=font)

    image.save(q4_chart_path)

print(f"Bar chart saved to: {q4_chart_path}")

differences = period_comparison.loc["Difference"]
if differences["SleepHours"] > 0:
    sleep_summary = f"average sleep is {differences['SleepHours']:.1f} hours higher"
elif differences["SleepHours"] < 0:
    sleep_summary = f"average sleep is {abs(differences['SleepHours']):.1f} hours lower"
else:
    sleep_summary = "average sleep is about the same"

print("\nQ4: Findings")
print(
    f"The final 7 days are the lowest-weight period, with average weight dropping from "
    f"{period_comparison.loc['First 7 Days', 'Weight']:.1f} kg to "
    f"{period_comparison.loc['Final 7 Days', 'Weight']:.1f} kg. "
    f"Average calories are {abs(differences['Calories']):.1f} lower, "
    f"average protein is {differences['Protein']:.1f} higher, "
    f"average steps are {differences['Steps']:.1f} higher, and "
    f"{sleep_summary} in the final 7 days."
)

print("\nQ4: Relationship to Weight Loss")
print(
    "These differences might be related to weight loss because the final 7 days combine lower "
    "calorie intake with higher protein and higher step counts, which can support a calorie "
    "deficit while preserving training quality. However, this is an observation, not proof. "
    "The dataset is small, and weight can also change because of water retention, sodium, "
    "digestion, stress, and measurement timing."
)
