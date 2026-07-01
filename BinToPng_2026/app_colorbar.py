import warnings
warnings.filterwarnings('ignore')

import glob
import numpy as np
from scipy.io import loadmat

import matplotlib.pyplot as plt
from mpl_toolkits.basemap import Basemap
import matplotlib.colors as colors

from PIL import Image

# OLCI : binning
# MODIS, VIIRS : bias
date = '20260102'

def make_image_chl(log10_chl, root_path, test_date):
    Chl_ = 10 ** (log10_chl)
    Chl_ = np.where(Chl_ > 10, 10, Chl_)
    Chl_ = np.where(Chl_ < 0.01, 0.01, Chl_)

    data = np.load(f'ref/tanzania_latlon.npz')
    lon = data['lon']
    lat = data['lat']
    data.close()

    fig = plt.figure(figsize=(13, 9))
    m = Basemap(projection='merc', 
                llcrnrlat=lat.min(), 
                urcrnrlat=lat.max(), 
                llcrnrlon=lon.min(), 
                urcrnrlon=lon.max(),
                resolution='h', epsg='4326')
    m.fillcontinents(color='white', lake_color='white', alpha=0)
    m.drawmapboundary(linewidth=0)
    m.pcolormesh(lon, lat, Chl_, norm=colors.LogNorm(vmin=0.01, vmax=10), latlon=True, cmap='jet', shading='auto')

    # NO COLOR BAR
    # interval = [0.01, 0.1, 1, 10]
    # bar = plt.colorbar(shrink=1, pad=0, ticks=interval, format='%g')
    # bar.set_label('$mg/m^3$', labelpad=-3, fontsize=12, color='white', rotation=0)
    # bar.ax.tick_params(colors='white', labelcolor='white')
    
    fig.patch.set_alpha(0.0)
    fig.savefig(f'{root_path}/result/chl_{test_date}.png', dpi=800, bbox_inches='tight', pad_inches=0, transparent=True)
    plt.close()
    
def getPngsize(pngfile1, pngfile2):
    img_before = Image.open(pngfile1)
    b_width, b_height = img_before.size
    print('chl: ',b_width, b_height)
    img_after = Image.open(pngfile2)
    a_width, a_height = img_after.size
    print('sst: ',a_width, a_height)
    
    w_diff = a_width-b_width
    h_diff = a_height-b_height
    print(w_diff, h_diff)

def main_chl(test_date):
    root_path = 'data'
    band_list = ['443', '490', '510', '560']
    sensor_list = ['OLCI', 'MODIS', 'VIIRS']
    grid_size = [521, 481]

    for band in band_list:
        globals()['rrs_mergin_{}'.format(band)] = np.zeros((grid_size[0], grid_size[1], len(sensor_list))) * np.nan

        for sensor in sensor_list:
            file_list = glob.glob(f'{root_path}/{sensor}_{test_date}.mat')
            print(file_list)

            sat_mat = loadmat(file_list[0])
            globals()['rrs_mergin_{}'.format(band)][:, :, sensor_list.index(sensor)] = sat_mat['rrs_{}'.format(band)]

        print('Merging : rrs_' + band)
        globals()['rrs_{}'.format(band)] = np.nanmean(globals()['rrs_mergin_{}'.format(band)], axis=2)

    rrs_b = np.zeros((rrs_443.shape[0], rrs_443.shape[1], 3)) * np.nan
    rrs_b[:, :, 0] = rrs_443
    rrs_b[:, :, 1] = rrs_490
    rrs_b[:, :, 2] = rrs_510
    rrs_b = np.where(rrs_b < 0, 0, rrs_b)
    X = np.log10(np.nanmax(rrs_b, axis=2) / rrs_560)
    log10_chl = 0.3272 - 2.9940 * X + 2.7218 * X ** 2 - 1.2259 * X ** 3 - 0.5683 * X ** 4
    
    make_image_chl(log10_chl, root_path, test_date)
    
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

    # NO COLOR BAR
    # cld = m.colorbar(shrink=1, pad=0.01)
    # cld.set_label('℃', labelpad=-3, fontsize=15, color='white', rotation=0)
    # cld.ax.tick_params(colors='white', labelcolor='white')
    
    fig.patch.set_alpha(0.0)
    fig.savefig(f'data/result/sst_{test_date}.png', dpi=800, bbox_inches='tight', pad_inches=0, transparent=True)
    plt.close()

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
    # main_chl('20260102')
    # print(f'Complete - {date}')
    # getPngsize('data/result/chl_20260102_colorbar.png', 'data/result/chl_20260102.png')
