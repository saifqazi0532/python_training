"""
Github steps
"""

# ---------------
# Install git software
# ---------------
# https://git-scm.com/docs
###########################

# ---------------
# How to interact with git repository
# ---------------
# Many ways, we can interact with git
# 1-way: using windows command prompt
# 2-way: Git GUI
# 3-way: Git Bash
# 4-way: Few IDEs like pycharm, VS Code etc
# Many other ways
#
# We will use windows command prompt
###########################

# ---------------
# Make python_training folder as git repository
# ---------------
# C:\Users\mahad>cd \
# C:\>cd python_training
# C:\python_training>git init
#
# NOW, python_training folder is git repository
###########################


# ---------------
# Add all files and folders to python_training git repository
# ---------------
# C:\python_training>git add concepts programs
#C:\python_training>git commit -m "Adding concepts and programs folder to git repository"
#
# NOW, all the files and folders are part of git repository
# and now, all commands checkin, checkout, taging, etc will work
###########################


# ---------------
# Create github account
# ---------------
# https://github.com/
###########################

# ---------------
# Create new reposiroty in github
# ---------------
# python_training
###########################

# ---------------
# Link both local git repository and github repository
# ---------------
# C:\python_training>git remote add origin https://github.com/mahadevaprabhug/python_training_27.git
#
# IMPORTANT: Here replace trainer github url with your github url
###########################

# ---------------
# Push all code to github
# ---------------
# C:\python_training>git push -u origin master
#
# NOW, all code will present in github
###########################

# ---------------
# Pull trainer code
# ---------------
# Step-1:
# create new directory some where "trainer_code"
#
# Step-2: make "trainer_code" folder as git repository
#C:\Users\mahad\Downloads\trainer_code>git init
#
# Step-3: Now like to trainer repository, because we need to pull
#   trainer code
# C:\Users\mahad\Downloads\trainer_code>git remote add origin https://github.com/mahadevaprabhug/python_training_27.git
#
# Step-4: Pull trainer code
# C:\Users\mahad\Downloads\trainer_code>git pull origin master
#
# NOW, we will be having trainer code inside the folder
###########################