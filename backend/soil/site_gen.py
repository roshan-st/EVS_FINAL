import math


def site_dimensions(area_km2):
    side=math.sqrt(area_km2)
    return side

def boundaries(lat,log,site):
    sidee=site_dimensions(site)
    ns=float(sidee/111)
    ew=sidee/(111*math.cos(math.radians(lat)))
    '''return ns,ew'''
    mn=lat+ns/2
    ms=lat-ns/2
    me=log+ew/2
    mw=log-ew/2
    '''return mn,ms,me,mw'''
    combined=[]
    grid_size = 32
    for row in range(grid_size):
        sample_lat = ms + ((row + 0.5) * (mn - ms) / grid_size)
        for column in range(grid_size):
            sample_lon = mw + ((column + 0.5) * (me - mw) / grid_size)
            combined.append((sample_lat, sample_lon))
    
    return combined
#print(boundaries(20.5,17.0,50))




    



