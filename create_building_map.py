#!/usr/bin/env python3
"""
Generate Interactive Building-Wise Map
Shows all buildings with energy performance and morphology metrics
"""

import pandas as pd
import folium
from folium import plugins
import numpy as np

print("Loading building data...")
# Load the sample building data
df = pd.read_csv('building_sample_map.csv')

print(f"Loaded {len(df):,} buildings")
print(f"Columns: {list(df.columns)[:10]}...")

# Create base map centered on Mumbai
center_lat = df['latitude'].mean()
center_lon = df['longitude'].mean()

print(f"Map center: {center_lat:.4f}, {center_lon:.4f}")

m = folium.Map(
    location=[center_lat, center_lon],
    zoom_start=12,
    tiles='OpenStreetMap',
    control_scale=True
)

# Add different tile layers
folium.TileLayer('cartodbpositron', name='Light Map').add_to(m)
folium.TileLayer('cartodbdark_matter', name='Dark Map').add_to(m)

# Define color scales for different metrics
def get_energy_color(score):
    """Color code by energy performance"""
    if pd.isna(score):
        return 'gray'
    elif score < 0.15:
        return '#2ecc71'  # Green - Excellent
    elif score < 0.25:
        return '#f1c40f'  # Yellow - Good
    elif score < 0.40:
        return '#e67e22'  # Orange - Fair
    else:
        return '#e74c3c'  # Red - Poor

def get_thermal_color(thermal_class):
    """Color code by thermal efficiency"""
    colors = {
        'Highly Compact': '#2ecc71',
        'Compact': '#3498db',
        'Moderate': '#f1c40f',
        'Inefficient': '#e67e22',
        'Highly Inefficient': '#e74c3c'
    }
    return colors.get(thermal_class, 'gray')

def get_height_color(floors):
    """Color code by building height"""
    if pd.isna(floors):
        return 'gray'
    elif floors < 3:
        return '#3498db'  # Blue - Low rise
    elif floors < 7:
        return '#2ecc71'  # Green - Mid rise
    elif floors < 15:
        return '#f1c40f'  # Yellow - High rise
    else:
        return '#e74c3c'  # Red - Skyscraper

# Create feature groups for different layers
energy_layer = folium.FeatureGroup(name='🔋 Energy Performance', show=True)
thermal_layer = folium.FeatureGroup(name='🏠 Thermal Efficiency', show=False)
height_layer = folium.FeatureGroup(name='🏢 Building Height', show=False)
landuse_layer = folium.FeatureGroup(name='🗺️ Land Use', show=False)

print("Creating building markers...")

# Add buildings to map
for idx, row in df.iterrows():
    if idx % 1000 == 0:
        print(f"Processing building {idx:,}...")
    
    # Skip if missing coordinates
    if pd.isna(row['latitude']) or pd.isna(row['longitude']):
        continue
    
    lat, lon = row['latitude'], row['longitude']
    
    # Prepare popup content
    popup_html = f"""
    <div style="font-family: Arial; width: 300px;">
        <h4 style="margin: 5px 0; color: #2c3e50;">Building Profile</h4>
        <hr style="margin: 5px 0;">
        
        <b>📍 Location:</b><br>
        Lat: {lat:.6f}, Lon: {lon:.6f}<br>
        Grid: {row.get('grid_id', 'N/A')}<br><br>
        
        <b>🏗️ Dimensions:</b><br>
        Footprint: {row.get('area_in_meters', 0):.1f} m²<br>
        Height: {row.get('building_height', 0):.1f} m<br>
        Floors: {row.get('building_floor', 0):.0f}<br>
        Volume: {row.get('total_built_up', 0):,.0f} m³<br><br>
        
        <b>🔬 Morphology:</b><br>
        Shape Coefficient: {row.get('shape_coefficient', 0):.3f}<br>
        Compactness: {row.get('compactness_index', 0):.3f}<br>
        PAR: {row.get('perimeter_area_ratio', 0):.3f}<br>
        F/E Ratio: {row.get('floor_envelope_ratio', 0):.3f}<br><br>
        
        <b>🔋 Energy:</b><br>
        Energy Score: {row.get('energy_consumption_score', 0):.3f}<br>
        Performance: {row.get('energy_performance', 'N/A')}<br>
        Thermal Class: {row.get('thermal_class_sc', 'N/A')}<br>
        Annual Penalty: {row.get('annual_energy_penalty_kwh', 0):,.0f} kWh<br><br>
        
        <b>🏙️ Context:</b><br>
        Land Use: {row.get('landuse', 'N/A')}<br>
        FSI: {row.get('fsi_individual', 0):.2f}<br>
        Data Source: {'ML Predicted' if row.get('is_predicted', False) else 'OSM Ground Truth'}<br>
        Confidence: {row.get('prediction_confidence', 1.0):.2%}
    </div>
    """
    
    # Energy Performance Layer
    folium.CircleMarker(
        location=[lat, lon],
        radius=3,
        color=get_energy_color(row.get('energy_consumption_score')),
        fill=True,
        fillColor=get_energy_color(row.get('energy_consumption_score')),
        fillOpacity=0.7,
        weight=1,
        popup=folium.Popup(popup_html, max_width=320)
    ).add_to(energy_layer)
    
    # Thermal Efficiency Layer
    folium.CircleMarker(
        location=[lat, lon],
        radius=3,
        color=get_thermal_color(row.get('thermal_class_sc')),
        fill=True,
        fillColor=get_thermal_color(row.get('thermal_class_sc')),
        fillOpacity=0.7,
        weight=1,
        popup=folium.Popup(popup_html, max_width=320)
    ).add_to(thermal_layer)
    
    # Height Layer
    folium.CircleMarker(
        location=[lat, lon],
        radius=3,
        color=get_height_color(row.get('building_floor')),
        fill=True,
        fillColor=get_height_color(row.get('building_floor')),
        fillOpacity=0.7,
        weight=1,
        popup=folium.Popup(popup_html, max_width=320)
    ).add_to(height_layer)

# Add layers to map
energy_layer.add_to(m)
thermal_layer.add_to(m)
height_layer.add_to(m)

# Add layer control
folium.LayerControl(position='topright', collapsed=False).add_to(m)

# Add legends
energy_legend_html = '''
<div style="position: fixed; 
     bottom: 50px; right: 50px; width: 200px; height: 160px; 
     background-color: white; z-index:9999; font-size:14px;
     border:2px solid grey; border-radius: 5px; padding: 10px">
     
<p style="margin: 0; font-weight: bold;">🔋 Energy Performance</p>
<p style="margin: 5px 0;"><span style="color: #2ecc71;">●</span> Excellent (< 0.15)</p>
<p style="margin: 5px 0;"><span style="color: #f1c40f;">●</span> Good (0.15-0.25)</p>
<p style="margin: 5px 0;"><span style="color: #e67e22;">●</span> Fair (0.25-0.40)</p>
<p style="margin: 5px 0;"><span style="color: #e74c3c;">●</span> Poor (> 0.40)</p>
</div>
'''

thermal_legend_html = '''
<div style="position: fixed; 
     bottom: 50px; right: 50px; width: 220px; height: 180px; 
     background-color: white; z-index:9999; font-size:14px;
     border:2px solid grey; border-radius: 5px; padding: 10px">
     
<p style="margin: 0; font-weight: bold;">🏠 Thermal Efficiency (SC)</p>
<p style="margin: 5px 0;"><span style="color: #2ecc71;">●</span> Highly Compact (< 0.30)</p>
<p style="margin: 5px 0;"><span style="color: #3498db;">●</span> Compact (0.30-0.50)</p>
<p style="margin: 5px 0;"><span style="color: #f1c40f;">●</span> Moderate (0.50-0.75)</p>
<p style="margin: 5px 0;"><span style="color: #e67e22;">●</span> Inefficient (0.75-1.00)</p>
<p style="margin: 5px 0;"><span style="color: #e74c3c;">●</span> Highly Inefficient (> 1.00)</p>
</div>
'''

height_legend_html = '''
<div style="position: fixed; 
     bottom: 50px; right: 50px; width: 200px; height: 160px; 
     background-color: white; z-index:9999; font-size:14px;
     border:2px solid grey; border-radius: 5px; padding: 10px">
     
<p style="margin: 0; font-weight: bold;">🏢 Building Height</p>
<p style="margin: 5px 0;"><span style="color: #3498db;">●</span> Low Rise (< 3 floors)</p>
<p style="margin: 5px 0;"><span style="color: #2ecc71;">●</span> Mid Rise (3-7 floors)</p>
<p style="margin: 5px 0;"><span style="color: #f1c40f;">●</span> High Rise (7-15 floors)</p>
<p style="margin: 5px 0;"><span style="color: #e74c3c;">●</span> Skyscraper (> 15 floors)</p>
</div>
'''

m.get_root().html.add_child(folium.Element(energy_legend_html))

# Add fullscreen button
plugins.Fullscreen().add_to(m)

# Add mouse position
plugins.MousePosition().add_to(m)

# Add measure control
plugins.MeasureControl(position='topleft').add_to(m)

# Add search functionality
plugins.Search(
    energy_layer,
    search_label='grid_id',
    placeholder='Search Grid ID',
    collapsed=True
).add_to(m)

# Add title
title_html = '''
<div style="position: fixed; 
     top: 10px; left: 60px; width: 500px; height: 60px; 
     background-color: white; z-index:9999; font-size:16px;
     border:2px solid grey; border-radius: 5px; padding: 10px; opacity: 0.9">
     
<h3 style="margin: 0; color: #2c3e50;">🏙️ Mumbai Building-Wise Analysis</h3>
<p style="margin: 5px 0; font-size: 12px;">Sample: 10,000 buildings | Energy, Morphology & Height Analysis</p>
</div>
'''
m.get_root().html.add_child(folium.Element(title_html))

# Save map
output_file = 'buildings_map.html'
m.save(output_file)

print(f"\n✅ Building map created successfully!")
print(f"📁 Saved to: {output_file}")
print(f"📊 Buildings plotted: {len(df):,}")
print(f"🗺️ Layers: Energy Performance, Thermal Efficiency, Building Height")
print(f"\n🌐 Open the file in a browser to explore!")

# Get statistics
print("\n📈 BUILDING STATISTICS:")
print(f"Energy Performance:")
print(f"  - Excellent: {len(df[df['energy_consumption_score'] < 0.15]):,} ({len(df[df['energy_consumption_score'] < 0.15])/len(df)*100:.1f}%)")
print(f"  - Good: {len(df[(df['energy_consumption_score'] >= 0.15) & (df['energy_consumption_score'] < 0.25)]):,}")
print(f"  - Fair: {len(df[(df['energy_consumption_score'] >= 0.25) & (df['energy_consumption_score'] < 0.40)]):,}")
print(f"  - Poor: {len(df[df['energy_consumption_score'] >= 0.40]):,}")

print(f"\nHeight Distribution:")
print(f"  - Low Rise (<3): {len(df[df['building_floor'] < 3]):,}")
print(f"  - Mid Rise (3-7): {len(df[(df['building_floor'] >= 3) & (df['building_floor'] < 7)]):,}")
print(f"  - High Rise (7-15): {len(df[(df['building_floor'] >= 7) & (df['building_floor'] < 15)]):,}")
print(f"  - Skyscraper (>15): {len(df[df['building_floor'] >= 15]):,}")

print(f"\nThermal Classes:")
thermal_counts = df['thermal_class_sc'].value_counts()
for cls, count in thermal_counts.items():
    print(f"  - {cls}: {count:,} ({count/len(df)*100:.1f}%)")
