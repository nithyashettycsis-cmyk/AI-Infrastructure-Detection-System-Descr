
import os
import uuid
from flask import Flask, request, render_template_string

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

HTML = """
<!DOCTYPE html>
<html>
<head>
<title>Smart Infrastructure Monitoring</title>
<meta name="viewport" content="width=device-width, initial-scale=1">
<style>
body {
    font-family: Arial, sans-serif;
    margin: 0;
    background: #eef4fb;
    color: #183153;
}
header {
    background: #123c69;
    color: white;
    padding: 25px 15px;
    text-align: center;
}
.container {
    max-width: 650px;
    margin: 25px auto;
    padding: 20px;
}
.card {
    background: white;
    padding: 22px;
    border-radius: 12px;
    box-shadow: 0 3px 12px #0001;
}
h2 { color: #123c69; }
label {
    display: block;
    margin-top: 15px;
    font-weight: bold;
}
input, select {
    width: 100%;
    padding: 12px;
    margin-top: 7px;
    box-sizing: border-box;
    border: 1px solid #ccd6e0;
    border-radius: 7px;
}
button {
    margin-top: 20px;
    width: 100%;
    padding: 14px;
    border: 0;
    border-radius: 7px;
    background: #1261a0;
    color: white;
    font-size: 16px;
}
.info {
    background: #e3f2fd;
    padding: 12px;
    border-radius: 8px;
    margin-top: 18px;
}
footer {
    text-align: center;
    padding: 20px;
    color: #61758a;
}
</style>
</head>
<body>
<header>
<h1>Smart Infrastructure Monitoring System</h1>
<p>AI-Based Public Infrastructure Damage Detection</p>
</header>

<div class="container">
<div class="card">
<h2>Citizen Complaint Portal</h2>
<p>Report damaged public infrastructure in your area.</p>

<form method="POST" enctype="multipart/form-data">
<label>Damage Category</label>
<select name="category" required>
<option value="">Select damage</option>
<option>Potholes</option>
<option>Road Cracks</option>
<option>Damaged Traffic Signals</option>
<option>Broken Streetlights</option>
<option>Damaged Manhole Covers</option>
<option>Garbage Accumulation</option>
</select>

<label>Upload Damage Photo</label>
<input type="file" name="photo" accept="image/*" required>

<label>Location</label>
<input type="text" name="location"
placeholder="Enter your area or location" required>

<button type="submit">Submit Complaint</button>
</form>

<div class="info">
<strong>How it works</strong>
<p>1. Upload a damage photo.</p>
<p>2. Select the damage category.</p>
<p>3. Enter the location.</p>
<p>4. Submit your complaint for review.</p>
</div>
</div>
</div>

<footer>Smart City | Public Infrastructure Monitoring</footer>
</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def home():
    message = ""

    if request.method == "POST":
        category = request.form.get("category", "")
        location = request.form.get("location", "")
        photo = request.files.get("photo")

        if photo and photo.filename:
            filename = str(uuid.uuid4()) + "_" + photo.filename
            photo.save(os.path.join(UPLOAD_FOLDER, filename))

        message = (
            "Complaint submitted successfully! "
            "Status: Pending. "
            "Your report will be reviewed."
        )

    return render_template_string(
        HTML + (
            '<script>const m = ' + repr(message) +
            '; if(m) alert(m);</script>'
        )
    )

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
