# Create virtual environment
python -m venv venv

# Mac/Linux:
source venv/bin/activate

pip install

# Save dependencies: 
pip freeze > requirements.txt

# Install latest Python
pyenv install 3.11.7
pyenv global 3.11.7

python3 --version

# Make yourself owner of a specific directory
sudo chown -R $(whoami) /path/to/directory

sudo mkdir /usr/local/my_project
sudo chown $(whoami) /usr/local/my_project

# 1. Install MySQL Connector
pip install PyMySQL

pip install python-dotenv

# Install pip
python get-pip.py

# Create necessary files
touch .env
touch app.py
touch requirements.txt


# Run your app
python3 app.py


# 1. instasll required packages of flask

pip3 install Flask Flask-CORS
