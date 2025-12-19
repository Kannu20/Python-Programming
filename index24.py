# Virtual Environment In Python

# A virtual environment is a tool used to isolate specific python environments on a single machine allowing you to work on a multiple project with different dependencies and packages without conflicts.
# This can be specially useful when working on projects that have conflicting packages version or packages that Compatible with each other.

# To create a virtual environment in python you can use the env module that comes with python.

# Create a vrital environment

# python -m venv myenv

# Activate the vritual environment (Linux/macOS)

# source myenv/bin/activate

# Activate the vritual environment (windows)

# myenv\Scripts\activate.bat

# Once the virtual environment is activated any packages that you instal using paypal be installed in the virtual environment rather than in the global python environment.
# This allows you to have a separate set of packages for each environment without affecting the packages installed in the global environment.

# To deactivate the virtual environment we can use deactivate command.
# Deactivate the virtual environment

# deactivate

# In addition to creating and activating a virtual environment it can be useful to create the requirements txt File that lists the packages and their versions that your project depends on.
# This file can be used to easily instal all the required packages in the new environment.

# To create a recruitment txt file you can use the pip freeze command which output a list of installed packages and their versions.

# pip freeze > requirements.txt

# pip install -r requirements.txt

# Using a virtual environment and requirements.txt the file can help you manage the dependencies for Our python project and ensure that our project are portable and can be easily set up on a new machine.