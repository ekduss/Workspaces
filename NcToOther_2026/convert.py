import os, sys, glob
import numpy as np
import pandas as pd

from datetime import datetime, timedelta
from pathlib import Path

from netCDF4 import Dataset
from osgeo import gdal
gdal.UseExceptions()
os.environ["GDAL_NETCDF_BOTTOMUP"] = "NO"

def gdal_translate(input, output):
    input_nc = gdal.Open(input)
    if input_nc is None:
        raise FileNotFoundError(f"Could not open Netcdf in GDAL: {input_nc}")
    
    gdal.Translate(
        output, 
        input_nc, 
        format="GTiff", 
        outputSRS="EPSG:4326"
    )
    
    print(f"Success, Saved to {output}")
    input_nc = None
    
def saved_csv(input, var, output):
    column_name = 'SST' if var == 'sst' else 'Chl'
    
    with Dataset(input, mode='r') as dataset:
        lons = dataset.variables['lon'][:]
        lats = dataset.variables['lat'][:]
        var = dataset.variables[var][:]
        
        lon_matrix, lat_matrix = np.meshgrid(lons, lats, sparse=True)
        df = pd.DataFrame({
            'Latitude': lat_matrix.flatten(),
            'Longitude': lon_matrix.flatten(),
            column_name: var.flatten()
        })
        df.to_csv(output, index=False)
    
    print(f"Success, Saved to {output}")

def classify_length(m):
    if m < 50:
        return "small"
    elif m <= 150:
        return "medium"
    else:
        return "large"
    
def saved_kml(input, output):
    df = pd.read_csv(input, encoding="euc-kr")
    
    df.columns = ['vessel_id', 'source', 'longitude', 'latitude', 'vessel_length_m']
    file_name = os.path.basename(input)
    fname_split = file_name.split('_')
    title = f"{fname_split[0]}_{fname_split[1]}"
    icon_color = "ff00ffff"
    
    kml_header = f"""<?xml version="1.0" encoding="UTF-8"?>
    <kml xmlns="http://www.opengis.net/kml/2.2">
      <Document>
        <name>{title}</name>
        <Style id="small">
          <IconStyle>
            <color>{icon_color}</color>
            <scale>1.0</scale>
            <Icon>
              <href>http://maps.google.com/mapfiles/kml/shapes/placemark_circle.png</href>
            </Icon>
          </IconStyle>
          <LabelStyle><scale>0.8</scale></LabelStyle>
        </Style>
        <Style id="medium">
          <IconStyle>
            <color>{icon_color}</color>
            <scale>1.2</scale>
            <Icon>
              <href>http://maps.google.com/mapfiles/kml/shapes/placemark_circle.png</href>
            </Icon>
          </IconStyle>
          <LabelStyle><scale>0.9</scale></LabelStyle>
        </Style>
        <Style id="large">
          <IconStyle>
            <color>{icon_color}</color>
            <scale>1.4</scale>
            <Icon>
              <href>http://maps.google.com/mapfiles/kml/shapes/placemark_circle.png</href>
            </Icon>
          </IconStyle>
          <LabelStyle><scale>1.0</scale></LabelStyle>
        </Style>
    """
    kml_footer = """
      </Document>
    </kml>
    """
    
    placemarks = []
    for _, row in df.iterrows():
        vid = str(round(row["vessel_id"]))
        source = str(row["source"])
        lon = float(row["longitude"])
        lat = float(row["latitude"])
        length_m = float(row["vessel_length_m"])
        
        cls = classify_length(length_m)
        desc = f"<![CDATA[<b>SAR ship ID</b>: {vid}<br/><b>Length</b>: {length_m:.1f}m<br/><br/>{source} ]]>"
        pm = f"""
        <Placemark>
          <name>{vid}</name>
          <styleUrl>#{cls}</styleUrl>
          <description>{desc}</description>
          <Point>
            <coordinates>{lon:.6f},{lat:.6f},0</coordinates>
          </Point>
        </Placemark>
        """
        placemarks.append(pm)
        
    kml_content = kml_header + "\n".join(placemarks) + kml_footer
    with open(output, "w", encoding="utf-8") as f:
        f.write(kml_content)
        print(f"Success, Saved to {output}")

def convert_sst(target_date = datetime.now() - timedelta(days=2)):
    date = target_date.strftime("%Y.%m%d")
    
    DATA_PATH = Path("./data")
    NC_DIR = DATA_PATH
    TIF_DIR = DATA_PATH / 'result'
    CSV_DIR = DATA_PATH / 'result'
    os.makedirs(TIF_DIR, exist_ok=True)
    os.makedirs(CSV_DIR, exist_ok=True)
    
    files = list(NC_DIR.glob(f'*{date}*.nc'))
    
    if len(files) == 0:
        print(f'Not found SST netcdf file in {date.replace(".","")}')
        exit()
    
    basename = os.path.basename(files[0])
    output_geotiff = TIF_DIR / f'{basename.replace(".nc", ".tif")}'
    output_csv = CSV_DIR / f'{basename.replace(".nc", ".csv")}'
    
    input_netcdf = files[0]
    variable_name = 'sst'
    subdataset_path = f'NETCDF:"{input_netcdf}":{variable_name}'
    
    gdal_translate(subdataset_path, output_geotiff)
    saved_csv(input_netcdf, variable_name, output_csv)

def convert_chl(target_date = datetime.now() - timedelta(days=4)):
    date = target_date.strftime("%Y%m%d")
    
    DATA_PATH = Path("./data")
    NC_DIR = DATA_PATH
    TIF_DIR = DATA_PATH / 'result'
    CSV_DIR = DATA_PATH / 'result'
    os.makedirs(TIF_DIR, exist_ok=True)
    os.makedirs(CSV_DIR, exist_ok=True)
    
    files = list(NC_DIR.glob(f'*{date}*.nc'))
    
    if len(files) == 0:
        print(f'Not found Chl-a netcdf file in {date}')
        exit()
        
    basename = os.path.basename(files[0])
    output_geotiff = TIF_DIR / f'{basename.replace(".nc", ".tif")}'
    output_csv = CSV_DIR / f'{basename.replace(".nc", ".csv")}'
    
    input_netcdf = files[0]
    variable_name = 'merged_daily_Chl'
    subdataset_path = f'NETCDF:"{input_netcdf}":{variable_name}'
    
    gdal_translate(subdataset_path, output_geotiff)
    saved_csv(input_netcdf, variable_name, output_csv)

def convert_ship(target_date = datetime.now()):
    date = target_date.strftime("%Y%m%d")
    
    DATA_PATH = Path("/data/tanzania/ship")
    CSV_DIR = DATA_PATH / 'comp' / date[:4] / date[4:6]
    KML_DIR = DATA_PATH / 'kml' / date[:4] / date[4:6]
    os.makedirs(KML_DIR, exist_ok=True)
    
    files = list(CSV_DIR.glob(f'*{date}*.csv'))
    
    if len(files) == 0:
        date_month = target_date.strftime("%Y%m")
        files = list(CSV_DIR.glob(f'*{date_month}*.csv'))
        files.sort()
        
        latest = str(files[-1])
        print(f'Not found Ship csv file in {date}, Use the latest file - {latest.split("_")[1]}')
    else:
        latest = str(files[0])
    
    basename = os.path.basename(latest)
    output_kml = KML_DIR / f'{basename.replace(".csv", ".kml")}'
    saved_kml(latest, output_kml)

if __name__ == '__main__':
    convert_sst(datetime(2026, 8, 4))
    convert_chl(datetime(2026, 8, 2))
    convert_ship()
    
    '''
    if len(sys.argv) == 2:
        date = str(sys.argv[1])
        target_date = datetime(int(date[0:4]), int(date[4:6]), int(date[6:8]))
        convert_sst(target_date)
        convert_chl(target_date)
        convert_ship(target_date)
    else:
        convert_sst()
        convert_chl()
        convert_ship()
    '''