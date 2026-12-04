import numpy as np
#data load 
vencover_k=np.genfromtxt('temperature.csv',delimiter=',', skip_header=1,usecols=1)
print(len(vencover_k)) #len mote data
mesingv=np.isnan(vencover_k)
print(np.sum(mesingv))
#avarage and avarage full this gavie 
mean_k=np.nanmean(vencover_k)
print(mean_k) #avarage

full_ind=np.where(np.isnan(vencover_k),mean_k,vencover_k)
#print(full_ind)  # pura data nan value ni sob full 
temp_c=full_ind-273.15   #kalvin thki c convert
#print("c temp ",temp_c)
mean_c=np.mean(temp_c) #avarae bir kroca 
std_c=np.std(temp_c) #prochurok
print(mean_c)
print(std_c)
