import pandas as pd

dff = pd.read_csv('Day 1/titanic/gender_submission.csv')
df = pd.read_csv('Day 1/titanic/train.csv')
# people survived in ship
survived_sum = dff['Survived'].sum()
print('Number of people survived in titanic ship is : ',survived_sum)
# average age 
average_age = df['Age'].mean()
print('Average age was : ',round(average_age,2))
#finding null value
print('Null value : ',df.isnull().sum())
# male and female count
print(df['Sex'].value_counts())


# number of passenger of pcclass 3
pcclass3 = df[df['Pclass']==3].shape[0]
print(pcclass3)


age = df[df['Age']<5].shape[0]
print(age)

# average fare of 1,2,3 cabin class

avg_fare = df.groupby('Pclass')['Fare'].mean()
print(avg_fare)

# survive rate of passengers

rate = df.groupby('Sex')['Survived'].mean()
print(rate)

# max and min age of titanic

max_age = df['Age'].max()
print(max_age)
# max and min age of titanic

min_age = df['Age'].min()
print(min_age)

# largest 5 fare in titanic

largest = df.nlargest(10,'Fare')
print(largest['Fare'])
