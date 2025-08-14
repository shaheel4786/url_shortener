from flask import Flask, request, redirect, render_template
import string, random

app = Flask(__name__)

# Store URLs in memory
url_map = {}

def generate_short_code(length=6):
    """Generate a random short code"""
    return ''.join(random.choices(string.ascii_letters + string.digits, k=length))

@app.route('/', methods=['GET', 'POST'])
def home():
    short_url = None
    if request.method == 'POST':
        original_url = request.form['url']
        short_code = generate_short_code()
        url_map[short_code] = original_url
        short_url = f"http://127.0.0.1:5000/{short_code}"
    return render_template('index.html', short_url=short_url)

@app.route('/<short_code>')
def redirect_url(short_code):
    original_url = url_map.get(short_code)
    if original_url:
        return redirect(original_url)
    return "Invalid Short URL", 404

if __name__ == '__main__':
    app.run(debug=True)
