from flask import Flask, render_template, request, jsonify

# Tell Flask to look inside your custom folder for all HTML files
app = Flask(__name__, template_folder='20260507/templates')

@app.route('/')
def index():
    # Flask already knows to look inside '20260507/templates', so just provide the filename
    return render_template('login.html')

@app.route('/register')
def register():
    return render_template('register.html')

@app.route('/board')
def board():
    return render_template('board.html')

@app.route('/settings')
def settings():
    return render_template('settings.html')

if __name__ == '__main__':
    # host='0.0.0.0' allows other devices on the Wi-Fi to connect
    app.run(debug=True, host='0.0.0.0', port=5000)