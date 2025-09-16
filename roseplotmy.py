# -*- coding: utf-8 -*-
"""
Created on Tue Sep 16 11:37:46 2025

@author: yue.meng
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# ---- Load Excel ----
file_path = "C:/Users/yue.meng/OneDrive - National University of Singapore/Desktop/yuecode/test dataset.xlsx"
excel_data = pd.ExcelFile(file_path)

# Load the data from each sheet (assumes the columns are exactly: 'sample number', 'spindle angle')
wt_data         = excel_data.parse('wt')
bko_data        = excel_data.parse('bko')
bko_rescue_data = excel_data.parse('bko+rescue')

def plot_radial_histogram(df, title):
    # take the angle column, ensure numeric, drop NaNs
    angles = pd.to_numeric(df["spindle angle"], errors="coerce").dropna()

    # 0–90° with 10° bins
    bins = np.arange(0, 91, 10)  # [0,10,20,...,90]
    counts, _ = np.histogram(angles, bins=bins)
    percentages = counts / len(angles) * 100.0

    # bin centers for bar positions
    centers_deg = (bins[:-1] + bins[1:]) / 2.0
    theta = np.deg2rad(centers_deg)

    # polar subplot (quarter circle)
    fig, ax = plt.subplots(subplot_kw={'projection': 'polar'}, figsize=(6, 6))

    # ---- Orientation: mirrored about y-axis ----
    ax.set_theta_zero_location('S')   # 0° at bottom
    ax.set_theta_direction(1)         # counter-clockwise (mirrored)
    ax.set_thetamin(0)
    ax.set_thetamax(90)

    # dashed reference rings for % ticks
    for pct in [10, 20, 30, 40, 50]:
        ax.plot(np.linspace(0, np.pi/2, 100), [pct]*100, '--', linewidth=0.7)

    # color bars: highlight bins whose center > 10°
    colors = ['orange' if c > 10 else 'lightgray' for c in centers_deg]
    ax.bar(theta, percentages, width=np.deg2rad(10), bottom=0,
           color=colors, edgecolor='black', linewidth=0.5)

    # radial ticks and title
    ax.set_rlabel_position(180)
    ax.set_rticks([10, 20, 30, 40, 50])
    ax.set_yticklabels(['10%', '20%', '30%', '40%', '50%'])
    ax.set_title(f"{title} ", va='bottom')

    return fig

# ---- Generate plots ----
fig1 = plot_radial_histogram(wt_data, 'WT')
fig2 = plot_radial_histogram(bko_data, 'BKO')
fig3 = plot_radial_histogram(bko_rescue_data, 'BKO + Rescue')

plt.show()