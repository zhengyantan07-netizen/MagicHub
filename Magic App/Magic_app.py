# Import Flask to create website
# Import render_template to display HTML files
from flask import Flask, render_template

# Create Flask application
# _name_ helps Flask locate project files
app = Flask (__name__)

# Tells Flask which URL should use the function below
# "/" represents homepage
@app.route('/')

# This runs when someone visits the homepage
def home():
    # Renders index.html file
    return render_template('index.html')

if __name__ == '__main__':
    app.run(debug=True)