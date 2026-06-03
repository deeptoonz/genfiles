import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns 
import numpy as np

star_df = pd.read_csv('cleaned_star_data.csv')
folder_name = "Star_Plots"
os.makedirs(folder_name, exist_ok = True)
base_dir = f'/Users/dechoudh/Documents/python/{folder_name}/'

star_df.info()
sns.scatterplot(
    data=star_df, 
    x='Temperature (K)', 
    y='Absolute magnitude(Mv)', 
    hue='Star type',        # Color-code by star type
    palette='deep'
)

plt.figure(figsize=(4.3,4.3))
plt.style.use('dark_background')
ax= star_df['Star type'].value_counts().plot(kind='bar', color=['Red','Yellow','Blue','Brown','Green'])
plt.bar_label(ax.containers[0], color='white')
plt.title('Visualze Star Color', color='Cyan', weight='bold')
plt.ylabel('Cluster', color='red', weight='bold')
plt.yticks(color='tab:pink')
plt.xticks(ticks=[0,1,2,3,4,5], labels=['Red','Yellow','Blue','Brown','Green','Red'], rotation=40)
plt.show()