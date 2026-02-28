import streamlit as st
import pandas as pd
import plotly.express as px


# set page layout
st.set_page_config(
    page_title="Myanmar Earthquake Info",
    layout="wide"
)

# add side bar
st.sidebar.title("ℹ️ About This App")
st.sidebar.info("""
**Myanmar Earthquake Info (1970 - 2025)**
       
        
This app provides a comprehensive look at seismic activities within the Myanmar region over the past 55 years.

* **Data Source:** USGS (United States Geological Survey).
* **Timeframe:** 1970 - 2025.
* **Features:** Interactive mapping with pop-up details, magnitude frequency analysis, and depth-intensity correlation.
""")

st.sidebar.markdown("---")
st.sidebar.write("Data Visualization Project by Geomap Myanmar")

# Add a title to the web app
st.title("Myanmar Earthquake Info")

# Read earthquake data from a CSV file
eq = pd.read_csv("eq_mm.csv")


# Use Ploty for interactive experience
st.subheader("Regional Seismic Activity Map")

eq['size_viz'] = eq['mag'] ** 3  

fig = px.scatter_mapbox(
    eq,
    lat='latitude',
    lon='longitude',
    size='size_viz',        
    color='mag',            
    hover_name='place',    
    hover_data={          
        'mag': True,
        'size_viz': False,
        'depth': True,
        'time': True,
        'latitude': False,
        'longitude': False
    },
    zoom=5,
    height=700,
    size_max=25,
    color_continuous_scale="Blues_r" 
)

fig.update_coloraxes(
    colorbar_title="magnitude"
)

# Add OSM Base Map 
fig.update_layout(mapbox_style="open-street-map")
fig.update_layout(margin={"r":0,"t":0,"l":0,"b":0})

st.plotly_chart(fig, use_container_width=True)


#Create Bar Chart/Histogram
st.subheader("Count of Earthquakes by Magnitude")
mag_counts = eq['mag'].value_counts().sort_index()
st.bar_chart(mag_counts)


#Create Scatter_chart
st.subheader("Depth vs. Magnitude")
st.scatter_chart(
    data=eq,
    x='mag',
    y='depth'
)

#Create Line_chart
st.subheader("Seismic Activity Timeline")
eq['time'] = pd.to_datetime(eq['time'])
st.line_chart(
    data=eq,
    x='time',
    y='mag'
)

