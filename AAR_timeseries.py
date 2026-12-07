#required pacakges
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

#import data after removing all BS text preceding column headers
data=pd.read_csv('CURVE_TEST.CSV')
peak_df=pd.read_csv('Areas.txt', sep='\s+')
print(peak_df['RetTime'].iloc[0])
#df['col_name'].iloc[0]
#plot the 206/238 ratio as a timeesries
#plt.plot(data['time'],data['intensity'], c='k', lw=1)
fig, ax = plt.subplots(figsize=(12,5))
ax.plot(data['time'],data['intensity'], c='k', lw=1)
#add a horizontal line corresponding to ~450Ma(?)
#plt.plot([0,6e4], [0.065,0.065])

#set initial x limit
ax.set_xlim(np.floor(peak_df['RetTime'].min()/10)*10,np.ceil(peak_df['RetTime'].max()/10)*10)
ax.set_ylim(0,1.2*data['intensity'].max())
#add labels
ax.set_xlabel('retention time (min)')
ax.set_ylabel('intensity (LU)')
for i in range(20):
	xpos=peak_df['RetTime'].iloc[i]
	ypos_temp = data.loc[data['time'].between(xpos-0.3, xpos+0.3), 'intensity'].max()
	if ypos_temp > 400:
		ypos=ypos_temp*1.05
	elif ypos_temp > 200:
		ypos=ypos_temp*1.15
	else:
		ypos=ypos_temp*1.25
	ax.text(xpos,ypos,peak_df['Name'].iloc[i],rotation=90, ha='center')
	ax.text(xpos,ypos_temp,np.round(peak_df['Area'].iloc[i]*100)/100,rotation=65, size=6,\
	stretch='condensed', style='italic')

#show plot
plt.show()