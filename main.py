import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import geopandas as gpd
from shapely.geometry import Point
# --- 1. Synthetic Data Generation ---
# Generate synthetic data for store locations, sales, and coordinates
np.random.seed(42)  # for reproducibility
num_stores = 100
data = {
    'StoreID': range(1, num_stores + 1),
    'Sales': np.random.randint(1000, 10000, size=num_stores),
    'Longitude': np.random.uniform(-122.5, -122, size=num_stores),
    'Latitude': np.random.uniform(37.7, 37.8, size=num_stores)
}
df = pd.DataFrame(data)
# Create geospatial data
geometry = [Point(xy) for xy in zip(df['Longitude'], df['Latitude'])]
gdf = gpd.GeoDataFrame(df, geometry=geometry, crs="EPSG:4326")
# --- 2. Geospatial Clustering and Sales Correlation ---
# (Simplified clustering for demonstration;  more sophisticated methods like DBSCAN could be used)
#  This example uses a simple k-means clustering for demonstration.  A real-world application would likely require more sophisticated techniques.
from sklearn.cluster import KMeans
kmeans = KMeans(n_clusters=5, random_state=0) # Choosing 5 clusters arbitrarily;  optimal k would need determination
gdf['Cluster'] = kmeans.fit_predict(gdf[['Longitude', 'Latitude']])
# Calculate average sales per cluster
cluster_sales = gdf.groupby('Cluster')['Sales'].mean()
# --- 3. Visualization ---
# Plot store locations and clusters
fig, ax = plt.subplots(1, 1, figsize=(10, 6))
gdf.plot(column='Cluster', categorical=True, legend=True, ax=ax, markersize=30, alpha=0.7)
plt.title('Store Locations and Clusters')
plt.xlabel('Longitude')
plt.ylabel('Latitude')
output_filename = 'store_clusters.png'
plt.savefig(output_filename)
print(f"Plot saved to {output_filename}")
# Bar plot of average sales per cluster
plt.figure(figsize=(10, 6))
sns.barplot(x=cluster_sales.index, y=cluster_sales.values)
plt.title('Average Sales per Cluster')
plt.xlabel('Cluster')
plt.ylabel('Average Sales')
output_filename = 'cluster_sales.png'
plt.savefig(output_filename)
print(f"Plot saved to {output_filename}")
# --- 4.  Further Analysis (Illustrative) ---
# In a real-world scenario, further analysis would involve:
# * More sophisticated clustering algorithms (DBSCAN, hierarchical clustering) to handle varying densities.
# * Incorporating additional data (demographics, competition, etc.)
# * Statistical tests to assess the significance of sales differences between clusters.
# * Spatial autocorrelation analysis to understand the spatial dependence of sales.
# * Optimization models to identify optimal locations for new stores.
print("Analysis complete.")