 #  CST1510 COURSEWORK 2 
 #  DATA MANAGEMENT APPLICATION

 # Student Name: Maliha Lawal
 # Student ID: M01110943
 # Module: CST1510

 # 1. Project Overview

 # The CST1510 Data Application is a python-based application developed using streamlit. It allows sers to register, login and interact with datasests across three subject areas: Data Science, Cyber Security and IT.


  # The project is organised into folders to separate the application pages, database functions, datasets and tests.
 # CST1510_CW2/
# │
# ├── main.py
# │
# ├── app_model/
# │   ├── __init__.py
# │   ├── ai.py
# │   ├── db.py
# │   ├── records.py
# │   ├── users.py
# │   ├── session.py
# │   └── schema.py
# │
# ├── pages/
# │   ├── Data_Science.py
# │   ├── Cyber_Security.py
# │   ├── IT.py
# │   └── sections/
# │       ├── data.py
# │       ├── dashboard.py
# │       ├── manage.py
# │       └── ask_ai.py
# │
# ├── DATA/
# │   ├── ai_data.db
# │   ├── cyber_data.db
# │   ├── it_data.db
# │   └── [CSV datasets]
# │
# ├── tests/
# │   └── test_project.py
# │
# ├── .streamlit/
# │   └── secrets.toml
# │
# ├── requirements.txt
# ├── .gitignore
# └── README.md

# 2. Databases and Datasets

# This application uses SQLite databases to store records for the three subect areas. The CSV datasets are stored in the DATA folder and then loaded into their respective databases.

# 3. Git Ignore and Excluded Files
 # This project includes a .gitignore file to prevent unnecessary and sensitive files from being uploaded to the Git repository.

 # The following files are excluded:




# .venv/.                    

# __pycache__/.              

# .ipynb_checkpoints/        

# .pytest_cache/.            

# .DS_Store.                 

# .env                       

# DATA/app.db               

# DATA/users.txt

# .streamlit/secrets.toml

# practice/

# Using .gitignore keeps the repository organizec and prevents sensitive information from being released.


# 4. Testing
 # Automated tests are included in the tests.py file. They chck important application functions. Run the tests running this in the terminal:

 # python -m pytest


# 5. How to Run the Application

#  The libraries to be installed for this appllication to run is located in the requirement.txt file. To install them all at once, the user should open the terminal and run this:

# pip install -r requirements.txt


# After the needed libraries are installed, run this in the terminal:

# streamlit run main.py

# This should take you to a web browser with your application running perfectly.

# 6. How to Use the Application
  
 # a.) Run the application.
 # b.)Register a new account and login
 # c.)Select Data Science, Cyber Security or IT
 # d.)Explore the dataset and dashboard
 # e.)Manage records when required
 # f.)Use AI to ask questions about the dataset