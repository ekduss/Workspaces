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
    
if __name__ == '__main__':
    convert_sst(datetime(2026, 8, 4))
    convert_chl(datetime(2026, 8, 2))
    
    '''
    if len(sys.argv) == 2:
        date = str(sys.argv[1])
        target_date = datetime(int(date[0:4]), int(date[4:6]), int(date[6:8]))
        convert_sst(target_date)
        convert_chl(target_date)
    else:
        convert_sst()
        convert_chl()
    '''