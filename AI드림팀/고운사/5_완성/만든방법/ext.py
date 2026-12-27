import rasterio,numpy as np
from rasterio.windows import from_bounds
from rasterio.warp import transform_bounds,reproject,Resampling
from rasterio.transform import from_origin
u='https://sentinel-cogs.s3.amazonaws.com/sentinel-s2-l2a-cogs/52/S/DF/2024/5/S2B_52SDF_20240518_0_L2A/TCI.tif'
b=(468000,4022000,493000,4048000)
with rasterio.open(u) as d:a=d.read(window=from_bounds(*b,d.transform))
print(a.shape,(a==0).all(0).mean());np.save('dem/s2b.npy',a)
D=np.zeros(a.shape[1:],np.float32)
with rasterio.open('dem/d.tif') as d:reproject(rasterio.band(d,1),D,dst_transform=from_origin(b[0],b[3],10,10),dst_crs='EPSG:32652',resampling=Resampling.cubic)
np.save('dem/Db.npy',D)
