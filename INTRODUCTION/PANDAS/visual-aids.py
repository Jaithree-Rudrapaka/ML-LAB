import pandas as pd
import matplotlib.pyplot as plt

data = {
    "Month": ["Jan", "Feb", "Mar", "Apr", "May"],
    "Sales": [200, 300, 250, 400, 350]
}

df = pd.DataFrame(data)

# Line Graph
df.plot(x="Month", y="Sales", kind="line",
        marker="o", title="Monthly Sales")
plt.show()

# Bar Chart
df.plot.bar(x="Month", y="Sales",
            title="Sales Bar Chart")
plt.show()

# Histogram
df["Sales"].plot.hist(bins=5,
                      title="Sales Distribution")
plt.show()

# Box Plot
df["Sales"].plot.box(title="Sales Box Plot")
plt.show()