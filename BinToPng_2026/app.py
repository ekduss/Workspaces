import warnings
warnings.filterwarnings('ignore')

import glob
import numpy as np
from scipy.io import loadmat

import matplotlib.pyplot as plt
from mpl_toolkits.basemap import Basemap
import matplotlib.colors as colors

from PIL import Image

def make_image_sst(lat, lon, sst, test_date):
    fig = plt.figure(figsize=(13, 9))
    m = Basemap(projection='merc', 
                llcrnrlat=lat.min(), 
                urcrnrlat=lat.max(), 
                llcrnrlon=lon.min(), 
                urcrnrlon=lon.max(),
                resolution='h', 
                epsg='4326')
    m.fillcontinents(color='gainsboro', lake_color='gainsboro', alpha=0)
    m.drawmapboundary(linewidth=0)
    m_lon, m_lat = m(lon, lat)
    m.pcolormesh(m_lon, m_lat, sst, cmap='jet')
    plt.clim(25, 32)
    
    fig.patch.set_alpha(0.0)
    title = f'data/result/sst_{test_date}.png'
    fig.savefig(title, dpi=800, bbox_inches='tight', pad_inches=0, transparent=True)
    plt.close()
    print(f'{title} saved')


def main_sst(test_date):
    root_path = 'data'
    bin_file = glob.glob(f'{root_path}/*{test_date[:4]}.{test_date[4:8]}*.bin')[0]
    
    latlon = np.load('ref/tanzania_latlon_extended.npz')
    extended_lat = latlon['lat']
    extended_lon = latlon['lon']
    lat = extended_lat[100:,:-100] # 621 to 521, 581 to 481
    lon = extended_lon[100:,:-100] # 621 to 521, 581 to 481
    
    bin_data = np.fromfile(bin_file, np.float32)
    extended_sst = bin_data.reshape(621, 581)   # 1D to 2D
    sst = extended_sst[100:,:-100]              # 621 to 521, 581 to 481
    sst = np.where(sst == -98, np.nan, sst)
    sst = np.where(sst == -100, np.nan, sst)
    sst = np.where(sst < -98, np.nan, sst)
    
    make_image_sst(lat, lon, sst, test_date)

if __name__ == '__main__':
    main_sst('20260119')