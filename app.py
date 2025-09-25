from flask import Flask, render_template

# Initialize the Flask application
app = Flask(__name__)

# Define a route for the homepage
@app.route('/')
def home():
    # Look for 'index.html' in the 'templates' folder and return it
    return render_template('index.html')

# This allows you to run the app directly
if __name__ == '__main__':
    app.run(host='0.0.0.0', debug=True)