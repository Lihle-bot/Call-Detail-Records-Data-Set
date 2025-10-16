#!/usr/bin/env python
# coding: utf-8

# In[3]:


import pandas as pd
from matplotlib import pyplot as plt
import numpy as np 


# In[6]:


dataset = pd.read_csv('C:\\Users\\Lenovo\\Documents\\Msc Big Data\\Big data analytics\\Assignent 3\\CDR Records - Sheet1.csv')
dataset


# In[8]:


dataset['Start Time']= pd.to_datetime(dataset['Start Time'])
dataset['Answer Time']=pd.to_datetime(dataset['Answer Time'])
dataset['End Time']=pd.to_datetime(dataset['End Time'])


# In[9]:


dataset


# In[10]:


dataset['Call duration']= dataset['End Time']- dataset['Answer Time']
dataset.head()


# In[11]:


#getting the maximum and minimum call duration.
maximum_call_duration = dataset['Call duration'].max()
minimum_call_duration = dataset['Call duration'].min()
Average_call = dataset['Call duration'].mean()

print(f'Maximum call duration :{maximum_call_duration}minutes')
print(f'Minimum call duration :{minimum_call_duration}minutes')
print(f'Average call duration during the day :{Average_call}minutes')


# In[12]:


#Get the maximum and minimum Start time.
starting_time = dataset['Start Time'].min()
end_time = dataset['Start Time'].max()

print(starting_time)
print(end_time)


# In[17]:


Placed_first_call =dataset['Start Time'] == dataset['Start Time'].min()
dataset.loc[Placed_first_call]                                          


# In[19]:


Placed_last_call =dataset['Start Time'] == dataset['Start Time'].max()
dataset.loc[Placed_last_call]  


# In[21]:


#Duration of the longest call
longest_call = dataset['Call duration']== dataset ['Call duration'].max()
dataset.loc[longest_call]


# In[22]:


#All minimum calls
longest_call_min = dataset['Call duration']==dataset['Call duration'].min()
dataset.loc[longest_call_min]


# In[23]:


dataset['Disposition'].unique()


# In[24]:


#Percentage of Disposition.
count_of_uniqueDisposition = dataset['Disposition'].value_counts()

total = count_of_uniqueDisposition['ANSWERED'] + count_of_uniqueDisposition['NO ANSWER'] + count_of_uniqueDisposition['FAILED']+count_of_uniqueDisposition['BUSY']

answered_pct = (count_of_uniqueDisposition['ANSWERED']/total)*100
answered_pct = round(answered_pct,2)

unanswered_pct = (count_of_uniqueDisposition['NO ANSWER']/total)*100
unanswered_pct = round(unanswered_pct,2)

Failed_pct = (count_of_uniqueDisposition['FAILED']/total)*100
Failed_pct = round(Failed_pct,2)

Busy_pct = (count_of_uniqueDisposition['BUSY']/total)*100
Busy_pct = round(Busy_pct,2)

print(f'The total number of calls that were attempted:{total} Calls.')
print(f'The percentage of answered calls in :{answered_pct}%')
print(f'The percentage of unanswered calls in :{unanswered_pct}%')
print(f'The percentage of Failed calls in :{Failed_pct}%')
print(f'The percentage of Busy calls in :{Busy_pct}%') 


# In[25]:


group_by_lastApp = dataset.groupby('Last app.')

#Total number of calls per defined group
total_calls_per_grp = dataset['Last app.'].value_counts()

group_by_lastApp['Disposition'].value_counts(normalize = True)


# In[26]:


group_by_lastApp['Action Type'].value_counts(normalize = True)


# In[27]:


group_by_lastApp['Log Userfield'].value_counts()


# In[28]:


count_of_unique = dataset['Disposition'].value_counts()

slices = [count_of_unique['ANSWERED'],count_of_unique['NO ANSWER'],count_of_unique['FAILED'],count_of_unique['BUSY']]
labels =['Answered Calls', 'Unanswered Calls','Failed Calls','Busy Calls']
#explode = [0.1,0.1,0.3,0.3]

plt.pie(slices,labels = labels, shadow = True, startangle = 180,autopct='%1.1F%%',
       wedgeprops ={'edgecolor':'black'})

plt.title("Pie chats for the desposition of calls")
plt.tight_layout()
plt.show()


# In[29]:


#Bar chat
group_by_lastApp['Log Userfield'].value_counts()


# In[33]:


#creating a frame.
bar_chatdata = pd.read_csv('C:\\Users\\Lenovo\\Documents\\Msc Big Data\\Big data analytics\\Assignent 3\\Table1.csv')
bar_chatdata


# In[34]:


x_values = bar_chatdata['Last app']
Internals = bar_chatdata['Internal'].to_numpy()
Inbound = bar_chatdata['Inbound'].to_numpy()
External = bar_chatdata['External'].to_numpy()
Outbound = bar_chatdata['Outbound'].to_numpy()

fig, ax = plt.subplots(figsize=(15,10))
width = 0.2

x_indexs = np.arange(len(x_values))
plt.xticks(ticks=x_indexs-width/2, labels = x_values, rotation=90)

ax.bar(x_indexs-width,Internals,label = 'Internal',width = width)
ax.bar(x_indexs,Inbound,label = 'Inbound',width = width,color ='slateblue')
ax.bar(x_indexs+width,External,label = 'External',width = width)
ax.bar(x_indexs+width+width,Outbound,label = 'Outbound',width = width)


#ret = ax.bar(x_indexs,_females,label = 'Females',width = width)
#ret[1].set_color('blue')
#ret1 = ax.bar(x_indexs-width,_males,label = 'Males',width = width)
#ret1[1].set_color('Orange')

for bar in ax.patches:
    bar_value = bar.get_height()
    text = f'{bar_value:,}'
    _text_positionX = bar.get_x() + width/2
    _text_positionY = bar.get_y() + bar_value
    bar_color = bar.get_facecolor()
    ax.text(_text_positionX,_text_positionY,text, ha = 'center', va = 'bottom',color = bar_color, size = 10, Bbox = dict(facecolor = bar_color, alpha =.1))

plt.xlabel('Last-App', size=20)
plt.ylabel('Log UserField', size=20)
plt.title('Frequency of Log-UserField per Last-App',size=20)


plt.tight_layout()
plt.legend()

#plt.savefig('C:\\Users\\ara\\Desktop\\BIG DATA\\SCDS5102-BIG DATA ANALYTICS\\ASSIGNMENT\\Last-App.jpg')

plt.show()


# In[ ]:




