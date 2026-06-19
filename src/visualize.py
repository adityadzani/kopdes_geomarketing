import os
import pandas as pd
import folium
from folium.plugins import MarkerCluster
import matplotlib.pyplot as plt
import numpy as np

ANALYSIS_FILE = 'data/processed/kopdes_analysis.csv'
DISTRICT_SUMMARY_FILE = 'data/processed/district_summary.csv'
COMPETITORS_FILE = 'data/raw/competitors.csv'

OUTPUT_MAP_DISTRICT = 'laporan-dan-visual/district_national_map.html'
OUTPUT_MAP_REGIONAL = 'laporan-dan-visual/detailed_regional_map.html'
OUTPUT_PLOT = 'laporan-dan-visual/correlation_analysis.png'

def get_color_for_pp(value, min_val, max_val):
    # Map purchasing power to a color scale (Yellow to Red)
    # Normalize between 0 and 1
    if max_val == min_val:
        norm = 0.5
    else:
        norm = (value - min_val) / (max_val - min_val)
        
    # Standard color hex codes for Yellow-Orange-Red gradient
    if norm < 0.25:
        return '#fee08b' # Light Yellow
    elif norm < 0.5:
        return '#fdae61' # Orange-Yellow
    elif norm < 0.75:
        return '#f46d43' # Orange-Red
    else:
        return '#d73027' # Deep Red

def create_district_map(df_dist, df_kopdes):
    print("   Creating District-Level National Map...")
    # Get mean coordinates for each district to place markers
    mean_coords = df_kopdes.groupby(['province', 'district'])[['latitude', 'longitude']].mean().reset_index()
    df_dist_coords = df_dist.merge(mean_coords, on=['province', 'district'], how='left')
    df_dist_coords = df_dist_coords.dropna(subset=['latitude', 'longitude'])
    
    # Initialize map centered on Indonesia
    m = folium.Map(location=[-2.5489, 118.0149], zoom_start=5, tiles='cartodbpositron')
    
    min_pp = df_dist_coords['purchasing_power_per_capita'].min()
    max_pp = df_dist_coords['purchasing_power_per_capita'].max()
    
    # Add Legend/Color bar info via Floating HTML
    legend_html = f'''
         <div style="position: fixed; 
                     bottom: 50px; left: 50px; width: 220px; height: 160px; 
                     border:2px solid grey; z-index:9999; font-size:12px;
                     background-color:white; opacity: 0.9; padding: 10px;">
         <b>Legend: Daya Beli (BPS)</b><br>
         <i style="background:#d73027;width:12px;height:12px;float:left;margin-right:8px;border-radius:50%;"></i> Tinggi (&gt; Rp 20jt/kapita/thn)<br>
         <i style="background:#f46d43;width:12px;height:12px;float:left;margin-right:8px;border-radius:50%;"></i> Sedang-Tinggi (Rp 13jt - 20jt)<br>
         <i style="background:#fdae61;width:12px;height:12px;float:left;margin-right:8px;border-radius:50%;"></i> Sedang-Rendah (Rp 9jt - 13jt)<br>
         <i style="background:#fee08b;width:12px;height:12px;float:left;margin-right:8px;border-radius:50%;"></i> Rendah (&lt; Rp 9jt/kapita/thn)<br>
         <hr style="margin:5px 0;">
         * Radius lingkaran = Jumlah Koperasi Desa
         </div>
         '''
    m.get_root().html.add_child(folium.Element(legend_html))
    
    for idx, row in df_dist_coords.iterrows():
        # Radius corresponds to total Kopdes (clamped between 5 and 35 for visual balance)
        radius = int(np.clip(row['total_kopdes'] / 15.0, 5, 35))
        color = get_color_for_pp(row['purchasing_power_per_capita'], min_pp, max_pp)
        
        popup_text = f"""
        <div style="font-family: Arial, sans-serif; font-size: 12px; width: 220px;">
            <h4 style="margin: 0 0 5px 0; color: #333;">{row['district']}</h4>
            <b>Provinsi:</b> {row['province']}<br>
            <b>Jumlah Kopdes:</b> {row['total_kopdes']:,}<br>
            <b>Daya Beli BPS:</b> Rp {row['purchasing_power_per_capita']*1000:,.0f} / thn<br>
            <b>Rerata Jarak Kompetitor:</b> {row['avg_distance_to_competitor_km']:.2f} km<br>
            <b>Rerata Kompetitor (2KM):</b> {row['avg_competitors_within_2km']:.2f} gerai
        </div>
        """
        
        folium.CircleMarker(
            location=[row['latitude'], row['longitude']],
            radius=radius,
            color=color,
            fill=True,
            fill_color=color,
            fill_opacity=0.6,
            popup=folium.Popup(popup_text, max_width=250)
        ).add_to(m)
        
    m.save(OUTPUT_MAP_DISTRICT)
    print(f"   Saved district map to {OUTPUT_MAP_DISTRICT}")

def create_regional_map(df_kopdes, df_comp):
    print("   Creating Detailed Regional Map (Focus: DKI Jakarta & Jawa Timur Sample)...")
    # To keep the map lightweight, we filter for DKI Jakarta (high density & urban)
    # and a sample of Jawa Timur (highest count)
    df_k_sub = pd.concat([
        df_kopdes[df_kopdes['province'] == 'DKI JAKARTA'],
        df_kopdes[df_kopdes['province'] == 'JAWA TIMUR'].sample(n=min(1500, len(df_kopdes[df_kopdes['province'] == 'JAWA TIMUR'])), random_state=42)
    ])
    
    # Filter competitors for the same regions
    df_c_sub = df_comp[df_comp['province'].isin(['DKI JAKARTA', 'JAWA TIMUR'])].copy()
    
    # Initialize map centered on Java region
    m = folium.Map(location=[-7.2575, 112.7521], zoom_start=8, tiles='cartodbpositron')
    
    # Marker cluster for Cooperatives
    marker_cluster = MarkerCluster(name="Koperasi Desa Merah Putih").add_to(m)
    
    for idx, row in df_k_sub.iterrows():
        popup_text = f"""
        <div style="font-family: Arial, sans-serif; font-size: 11px;">
            <b>Name:</b> {row['name']}<br>
            <b>Subdistrict:</b> {row['subdistrict']}<br>
            <b>District:</b> {row['district']}<br>
            <b>Nearest Competitor:</b> {row['nearest_competitor_brand']} ({row['distance_to_competitor_km']:.2f} km)<br>
            <b>Competitors within 2KM:</b> {row['competitors_within_2km']} stores
        </div>
        """
        folium.Marker(
            location=[row['latitude'], row['longitude']],
            icon=folium.Icon(color='red', icon='home', prefix='fa'),
            popup=folium.Popup(popup_text, max_width=200)
        ).add_to(marker_cluster)
        
    # Feature group for competitors
    fg_competitors = folium.FeatureGroup(name="Competitor Retailers (Alfamart / Indomaret)").add_to(m)
    
    # Draw competitor markers (limited to 3000 to prevent lag)
    df_c_sub_sample = df_c_sub.sample(n=min(3000, len(df_c_sub)), random_state=42) if len(df_c_sub) > 3000 else df_c_sub
    
    for idx, row in df_c_sub_sample.iterrows():
        color = 'blue' if row['brand'] == 'Indomaret' else 'orange'
        icon_char = 'I' if row['brand'] == 'Indomaret' else 'A'
        
        popup_text = f"<b>{row['name']}</b> ({row['brand']})"
        
        folium.Marker(
            location=[row['latitude'], row['longitude']],
            icon=folium.Icon(color=color, icon='shopping-cart', prefix='fa'),
            popup=popup_text
        ).add_to(fg_competitors)
        
    folium.LayerControl().add_to(m)
    m.save(OUTPUT_MAP_REGIONAL)
    print(f"   Saved detailed regional map to {OUTPUT_MAP_REGIONAL}")

def create_plots(df_dist):
    print("   Generating Correlation Plots...")
    fig, axes = plt.subplots(1, 2, figsize=(15, 6))
    
    # Plot 1: Purchasing Power vs Avg Competitors within 2KM
    axes[0].scatter(
        df_dist['purchasing_power_per_capita'] / 1000.0, # Convert back to million rupiah
        df_dist['avg_competitors_within_2km'], 
        alpha=0.6, color='coral', edgecolors='w'
    )
    # Add trend line
    x = df_dist['purchasing_power_per_capita'] / 1000.0
    y = df_dist['avg_competitors_within_2km']
    m, b = np.polyfit(x, y, 1)
    axes[0].plot(x, m*x + b, color='darkred', linestyle='--', linewidth=1.5, label=f'Trendline (y={m:.3f}x+{b:.2f})')
    
    axes[0].set_title('Daya Beli vs Persaingan Ritel Terdekat', fontsize=12, fontweight='bold')
    axes[0].set_xlabel('Daya Beli (Pengeluaran per Kapita, Juta Rp/Thn)', fontsize=10)
    axes[0].set_ylabel('Rerata Ritel Modern (Alfamart/Indomaret) dalam 2 KM', fontsize=10)
    axes[0].grid(True, linestyle=':', alpha=0.6)
    axes[0].legend()
    
    # Plot 2: Purchasing Power vs Total Kopdes Count
    axes[1].scatter(
        df_dist['purchasing_power_per_capita'] / 1000.0,
        df_dist['total_kopdes'], 
        alpha=0.6, color='teal', edgecolors='w'
    )
    # Add trend line
    x2 = df_dist['purchasing_power_per_capita'] / 1000.0
    y2 = df_dist['total_kopdes']
    m2, b2 = np.polyfit(x2, y2, 1)
    axes[1].plot(x2, m2*x2 + b2, color='darkblue', linestyle='--', linewidth=1.5, label=f'Trendline (y={m2:.3f}x+{b2:.2f})')
    
    axes[1].set_title('Daya Beli vs Jumlah Koperasi Desa Terbentuk', fontsize=12, fontweight='bold')
    axes[1].set_xlabel('Daya Beli (Pengeluaran per Kapita, Juta Rp/Thn)', fontsize=10)
    axes[1].set_ylabel('Total Koperasi Desa per Kabupaten/Kota', fontsize=10)
    axes[1].grid(True, linestyle=':', alpha=0.6)
    axes[1].legend()
    
    plt.tight_layout()
    os.makedirs(os.path.dirname(OUTPUT_PLOT), exist_ok=True)
    plt.savefig(OUTPUT_PLOT, dpi=300)
    plt.close()
    print(f"   Saved correlation plot to {OUTPUT_PLOT}")

def main():
    print("1. Loading analysis data...")
    if not os.path.exists(ANALYSIS_FILE) or not os.path.exists(DISTRICT_SUMMARY_FILE) or not os.path.exists(COMPETITORS_FILE):
        print("Error: Required analysis files not found. Run analyze.py first.")
        return
        
    df_kopdes = pd.read_csv(ANALYSIS_FILE)
    df_dist = pd.read_csv(DISTRICT_SUMMARY_FILE)
    df_comp = pd.read_csv(COMPETITORS_FILE)
    
    print(f"   Loaded data. Ready to visualize.")
    
    # Create Directories if not exist
    os.makedirs('maps', exist_ok=True)
    os.makedirs('plots', exist_ok=True)
    
    # 2. Generate Maps
    create_district_map(df_dist, df_kopdes)
    create_regional_map(df_kopdes, df_comp)
    
    # 3. Generate Charts
    create_plots(df_dist)
    
    print("\nVisualization completed successfully!")

if __name__ == '__main__':
    main()
