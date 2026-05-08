# app.py

```python
from flask import Flask, render_template_string, request

app = Flask(__name__)

HTML = '''
<!DOCTYPE html>
<html>
<head>
    <title>CAD CAM Lab</title>
    <style>
        body {
            font-family: Arial, sans-serif;
            background-color: #f4f4f4;
            text-align: center;
            padding: 40px;
        }
        .container {
            background: white;
            padding: 30px;
            border-radius: 10px;
            width: 400px;
            margin: auto;
            box-shadow: 0px 0px 10px gray;
        }
        input, button {
            padding: 10px;
            margin: 10px;
            width: 80%;
        }
        button {
            background-color: #007BFF;
            color: white;
            border: none;
            cursor: pointer;
        }
        button:hover {
            background-color: #0056b3;
        }
        h1 {
            color: #333;
        }
    </style>
</head>
<body>
    <div class="container">
        <h1>CAD CAM Lab Web App</h1>
        <p>Mechanical Engineering Project</p>

        <form method="POST">
            <input type="number" step="any" name="length" placeholder="Enter Length" required>
            <input type="number" step="any" name="width" placeholder="Enter Width" required>
            <button type="submit">Calculate Area</button>
        </form>

        {% if area %}
            <h2>Calculated Area: {{ area }}</h2>
        {% endif %}
    </div>
</body>
</html>
'''

@app.route('/', methods=['GET', 'POST'])
def home():
    area = None

    if request.method == 'POST':
        length = float(request.form['length'])
        width = float(request.form['width'])
        area = length * width

    return render_template_string(HTML, area=area)

if __name__ == '__main__':
    app.run(debug=True)
```

---

# requirements.txt

```txt
Flask==3.0.3
```

---

# How to Run the Project

1. Install Python in your computer.
2. Create a folder and save:

   * `app.py`
   * `requirements.txt`
3. Open terminal in that folder.
4. Install requirements:

```bash
pip install -r requirements.txt
```

5. Run the app:

```bash
python app.py
```

6. Open browser and visit:

```text
http://127.0.0.1:5000
```

---

# Upload on GitHub

1. Create account on:
   urlGitHub[https://github.com](https://github.com)

2. Create a new repository.

3. Upload both files.

4. Commit changes.

5. Your CAD/CAM lab project will be available online.
