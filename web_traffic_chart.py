import matplotlib.pyplot as plt
import numpy as np

# Data
months = ["07/2019", "08/2019", "09/2019", "10/2019", "11/2019"]
searches = [50, 53, 59, 56, 62]
direct = [39, 47, 42, 51, 51]
social_media = [70, 80, 90, 87, 92]

x = np.arange(len(months))
width = 0.25

# Figure
fig, ax = plt.subplots(figsize=(10,7))

# Bars WITH borders
bars1 = ax.bar(x - width, searches, width, label="Searches", color="#2a9df4",
               edgecolor='black', linewidth=1, zorder=3)
bars2 = ax.bar(x, direct, width, label="Direct", color="#e97fb0",
               edgecolor='black', linewidth=1, zorder=3)
bars3 = ax.bar(x + width, social_media, width, label="Social Media", color="#ffb400",
               edgecolor='black', linewidth=1, zorder=3)

# Add numbers on top of each bar
def add_labels(bars, offset=1):
    for b in bars:
        h = b.get_height()
        ax.text(b.get_x() + b.get_width()/2, h + offset, str(h),
                ha='center', va='bottom', fontsize=10)

add_labels(bars1)
add_labels(bars2)
add_labels(bars3)

# Axes ticks and limits
ax.set_xticks(x)
ax.set_xticklabels(months)
ax.set_ylim(0, 110)
ax.set_yticks([0, 20, 40, 60, 80, 100])
ax.set_axisbelow(True)
ax.yaxis.grid(True, linestyle='--', linewidth=0.5, alpha=0.4)

# Spines
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)
ax.spines['left'].set_linewidth(0.8)
ax.spines['bottom'].set_linewidth(0.8)

# Axis labels properly positioned
ax.set_xlabel("months", fontsize=12, fontweight='bold')
ax.set_ylabel("visitors\nin thousands", fontsize=12, fontweight='bold', rotation=0)

# Adjust label positions for clarity
ax.xaxis.set_label_coords(0.95, -0.08)  
ax.yaxis.set_label_coords(-0.12, 0.95)

# Add arrowheads to axes
ax.annotate('', xy=(1.02, 0), xytext=(0, 0), xycoords='axes fraction',
            arrowprops=dict(arrowstyle='->', lw=1.0, clip_on=False))
ax.annotate('', xy=(0, 1.02), xytext=(0, 0), xycoords='axes fraction',
            arrowprops=dict(arrowstyle='->', lw=1.0, clip_on=False))

# Title
ax.set_title("Visitors by Web Traffic Sources", fontsize=14, fontweight='bold', pad=20)

# Legend below the X-axis
ax.legend(ncol=3, loc='upper center', bbox_to_anchor=(0.5, -0.15), frameon=True)

plt.tight_layout()
plt.show()



