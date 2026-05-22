"""
About pandas library:
https://pypi.org/project/pandas/
"""

"""
About pandas library:
- pandas library is for tabular data processing like xlsx, csv, database etc
- pandas library will be having many functions and many classes
- Few function names are read_csv, read_excel, read_json etc
- Few class names DataFrame class, Series class etc

Main class is DataFrame class
- DataFrame class will be having methods related to tabular data processing
"""
print("Inside pandas library")
print("-"*20)
# ---------------

import pandas as pd
print(dir(pd))

print("#"*40, end="\n\n")
###########################

print("Inside DataFrame class")
print("-"*20)
# ---------------

import pandas as pd
print(dir(pd.DataFrame))

print("#"*40, end="\n\n")
###########################

print("DataFrame example-1")
print("Store the data")
print("-"*20)
# ---------------

my_df = pd.DataFrame([ [10, 20, 30, 40, 50], [60, 70, 80, 90, 100], [110, 120, 130, 140, 150], [160, 170, 180, 190, 200], [220, 230, 240, 250, 260] ])
print(my_df)

print("#"*40, end="\n\n")
###########################

print("DataFrame example-2")
print("Providing names to rows and columns")
print("-"*20)
# ---------------

my_df = pd.DataFrame([
                        [10, 20, 30, 40, 50],
                       [60, 70, 80, 90, 100],
                       [110, 120, 130, 140, 150],
                       [160, 170, 180, 190, 200],
                       [220, 230, 240, 250, 260] ],
                        index=["r1", "r2", "r3", "r4", "r5"],
                        columns=["c1","c2","c3","c4","c5"]
                     )
print(my_df)

print("#"*40, end="\n\n")
###########################
print("Slicing:")
print("-"*20)
# ---------------

my_df = pd.DataFrame([
                        [10, 20, 30, 40, 50],
                       [60, 70, 80, 90, 100],
                       [110, 120, 130, 140, 150],
                       [160, 170, 180, 190, 200],
                       [220, 230, 240, 250, 260] ]
                     )
print("my_df:", my_df, sep="\n", end="\n\n")

# iloc[ row indexes  ,  column indexes]

one_cell = my_df.iloc[ 2 , 2]
print("one_cell:", one_cell, sep="\n", end="\n\n")

print("#"*40, end="\n\n")
###########################
print("Slicing:")
print("-"*20)
# ---------------

my_df = pd.DataFrame([
                        [10, 20, 30, 40, 50],
                       [60, 70, 80, 90, 100],
                       [110, 120, 130, 140, 150],
                       [160, 170, 180, 190, 200],
                       [220, 230, 240, 250, 260] ]
                     )
print("my_df:", my_df, sep="\n", end="\n\n")

# iloc[ row indexes  ,  column indexes]

one_row = my_df.iloc[ 2 ] # No need to specify column index
print("one_row:", one_row, sep="\n", end="\n\n")

print("#"*40, end="\n\n")
###########################
print("Slicing:")
print("-"*20)
# ---------------

my_df = pd.DataFrame([
                        [10, 20, 30, 40, 50],
                       [60, 70, 80, 90, 100],
                       [110, 120, 130, 140, 150],
                       [160, 170, 180, 190, 200],
                       [220, 230, 240, 250, 260] ]
                     )
print("my_df:", my_df, sep="\n", end="\n\n")

# iloc[ row indexes  ,  column indexes]

one_column = my_df.iloc[ : , 2 ]
# - For rows, we need to specify :
# - For rows, we didnt provide any start index and any end index
#       which means, from beginning to end. other way, it says all rows
print("one_column:", one_column, sep="\n", end="\n\n")

print("#"*40, end="\n\n")
###########################
print("Slicing:")
print("-"*20)
# ---------------

my_df = pd.DataFrame([
                        [10, 20, 30, 40, 50],
                       [60, 70, 80, 90, 100],
                       [110, 120, 130, 140, 150],
                       [160, 170, 180, 190, 200],
                       [220, 230, 240, 250, 260] ]
                     )
print("my_df:", my_df, sep="\n", end="\n\n")

# iloc[ row indexes  ,  column indexes]

few_rows = my_df.iloc[ 1 : 4] # no need to specify, column index
print("few_rows:", few_rows, sep="\n", end="\n\n")

print("#"*40, end="\n\n")
###########################
print("Slicing:")
print("-"*20)
# ---------------

my_df = pd.DataFrame([
                        [10, 20, 30, 40, 50],
                       [60, 70, 80, 90, 100],
                       [110, 120, 130, 140, 150],
                       [160, 170, 180, 190, 200],
                       [220, 230, 240, 250, 260] ]
                     )
print("my_df:", my_df, sep="\n", end="\n\n")

# iloc[ row indexes  ,  column indexes]

few_columns = my_df.iloc[ : , 1 : 4]
print("few_columns:", few_columns, sep="\n", end="\n\n")

print("#"*40, end="\n\n")
###########################
print("Slicing:")
print("-"*20)
# ---------------

my_df = pd.DataFrame([
                        [10, 20, 30, 40, 50],
                       [60, 70, 80, 90, 100],
                       [110, 120, 130, 140, 150],
                       [160, 170, 180, 190, 200],
                       [220, 230, 240, 250, 260] ]
                     )
print("my_df:", my_df, sep="\n", end="\n\n")

# iloc[ row indexes  ,  column indexes]

few_rows_few_columns = my_df.iloc[1  : 4 , 1 : 4]
print("few_rows_few_columns:", few_rows_few_columns, sep="\n", end="\n\n")

print("#"*40, end="\n\n")
###########################
