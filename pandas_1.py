import pandas

#DataFrame Fruits
fruits = pandas.DataFrame({'Apples': [30], 'Bananas': [21]})

#Create a dataframe fruit_sales with custom indices
fruit_sales = pd.DataFrame({'Apples': [35, 41], 'Bananas': [21, 34]}, index=['2017 Sales', '2018 Sales'])

#Create a variable ingredients with a Series that looks like:
#Flour     4 cups
#Milk       1 cup
#Eggs     2 large
#Spam       1 can
#Name: Dinner, dtype: object
ingredients = pd.Series(['4 cups', '1 cup', '2 large', '1 can'], index=['Flour', 'Milk', 'Eggs', 'Spam'], name='Dinner')

#Read the following csv dataset of wine reviews into a DataFrame called reviews:
#The filepath to the csv file is ../input/wine-reviews/winemag-data_first150k.csv
reviews = pd.read_csv("../input/wine-reviews/winemag-data_first150k.csv", index_col = 0)
reviews.head()

#Run the cell below to create and display a DataFrame called animals. write code to save this DataFrame to disk as a csv file with the name cows_and_goats.csv.
animals = pd.DataFrame({'Cows': [12, 20], 'Goats': [22, 19]}, index=['Year 1', 'Year 2'])
animals.to_csv('cows_and_goats.csv', index = True)
