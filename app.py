from flask import Flask, redirect

app = Flask(__name__)

# Redirect root and any path to new URL
@app.route('/', defaults={'path': ''})
@app.route('/<path:path>')
def redirect_all(path):
    # Redirect permanently (301) or temporarily (302)
    return redirect("https://your-target-link.com", code=301)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)  # Render default port 10000 or $PORT env var if used
