import pandas as pd
import matplotlib.pyplot as plt
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score
from sklearn.preprocessing import StandardScaler

df = pd.read_csv("synthetic_sales.csv", parse_dates=["order_date"])

today = pd.Timestamp("2026-09-28")

last_order = df.groupby("customer_id")["order_date"].max()
recency = (today - last_order).dt.days
frequency = df.groupby("customer_id")["order_date"].count()
monetary = df.groupby("customer_id")["total_amount"].sum()

rfm = pd.DataFrame({"recency": recency, "frequency": frequency, "monetary": monetary}).reset_index()

print(rfm.head())
print("\nRFM shape:", rfm.shape)

features = rfm[["recency", "frequency", "monetary"]]

scaler = StandardScaler()
scaled_features = scaler.fit_transform(features)

kmeans = KMeans(n_clusters=4, random_state=42, n_init=10)
rfm["segment"] = kmeans.fit_predict(scaled_features)

segment_summary = rfm.groupby("segment")[["recency", "frequency", "monetary"]].mean().round(1)
segment_summary["customer_count"] = rfm.groupby("segment")["customer_id"].count()

print("\n--- Segment Summary ---")
print(segment_summary)

# --- Choosing k ---
k_values = list(range(2, 9))
models = [KMeans(n_clusters=k, random_state=42, n_init=10).fit(scaled_features) for k in k_values]
inertias = [m.inertia_ for m in models]
silhouettes = [silhouette_score(scaled_features, m.labels_) for m in models]

print("\n--- Choosing k ---")
print(pd.DataFrame({"k": k_values, "inertia": inertias, "silhouette": silhouettes}).round(3))

# --- Plots ---
fig, axes = plt.subplots(1, 2, figsize=(11, 4))

axes[0].plot(k_values, inertias, marker="o")
axes[0].set_title("Elbow method")
axes[0].set_xlabel("k (number of clusters)")
axes[0].set_ylabel("Inertia")

axes[1].scatter(rfm["frequency"], rfm["monetary"], c=rfm["segment"], cmap="viridis", s=15)
axes[1].set_title("Customer segments (k=4)")
axes[1].set_xlabel("Frequency (orders)")
axes[1].set_ylabel("Monetary (PLN)")

plt.tight_layout()
plt.savefig("segments.png", dpi=150)
plt.show()

rfm.to_csv("customer_segments.csv", index=False)