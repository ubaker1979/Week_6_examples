import cartopy.crs as ccrs
import matplotlib.pyplot as plt
import cartopy.io.shapereader as shpreader
from cartopy.feature import ShapelyFeature


ax = plt.axes(projection=ccrs.Mollweide())
ax.stock_img()
places = shpreader.Reader("C:\GIS 4085 Python Programming II in GIS\Week 6\Week6_Data\Week6_Data\ColoradoUTM.shp")
co = [place for place in places.records() if place.attributes["NAME20"] == "Colorado"][0]
places_feature = ShapelyFeature([co.geometry], ccrs.UTM("13N"), facecolor="blue", edgecolor="black", lw=1)
ax.add_feature(places_feature)
plt.savefig("Colorado.svg")
plt.show()

