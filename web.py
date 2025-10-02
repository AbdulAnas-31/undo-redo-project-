from flask import Flask, render_template_string, request, session

app = Flask(__name__)
app.secret_key = 'your_secret_key' # Needed for session

HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>Undo/Redo Web Editor</title>
    <style>
        body {
            background: linear-gradient(135deg, #f8fafc 0%, #a7c7e7 100%);
            font-family: 'Segoe UI', Arial, sans-serif;
            margin: 0;
            padding: 0;
        }
        .container {
            max-width: 700px;
            margin: 40px auto;
            background: #fff;
            border-radius: 18px;
            box-shadow: 0 8px 32px 0 rgba(31, 38, 135, 0.18);
            padding: 32px 40px 40px 40px;
        }
        h2 {
            text-align: center;
            color: #3a3a3a;
            margin-bottom: 24px;
            letter-spacing: 1px;
        }
        textarea {
            width: 100%;
            min-height: 250px;
            border-radius: 10px;
            border: 1.5px solid #a7c7e7;
            padding: 16px;
            font-size: 1.1em;
            background: #f4f8fb;
            color: #222;
            resize: vertical;
            margin-bottom: 24px;
            box-sizing: border-box;
            transition: border 0.2s;
        }
        textarea:focus {
            border: 2px solid #5b9bd5;
            outline: none;
            background: #eaf3fb;
        }
        .button-group {
            display: flex;
            justify-content: center;
            gap: 18px;
        }
        button {
            background: linear-gradient(90deg, #5b9bd5 0%, #6dd5ed 100%);
            color: #fff;
            border: none;
            border-radius: 8px;
            padding: 12px 28px;
            font-size: 1em;
            font-weight: 500;
            cursor: pointer;
            box-shadow: 0 2px 8px rgba(91, 155, 213, 0.15);
            transition: background 0.2s, transform 0.1s;
        }
        button:hover {
            background: linear-gradient(90deg, #6dd5ed 0%, #5b9bd5 100%);
            transform: translateY(-2px) scale(1.04);
        }
        @media (max-width: 600px) {
            .container {
                padding: 18px 8px 24px 8px;
            }
            textarea {
                min-height: 140px;
            }
        }
    </style>
</head>
<body>
    <div class="container">
        <h2>Undo/Redo Web Editor</h2>
        <form method="post">
            <textarea name="text" placeholder="Start typing...">{{ text }}</textarea>
            <div class="button-group">
                <button name="action" value="save">💾 Save State</button>
                <button name="action" value="undo">↩️ Undo</button>
                <button name="action" value="redo">↪️ Redo</button>
            </div>
        </form>
    </div>
</body>
</html>
"""

def get_stacks():
    if 'undo_stack' not in session:
        session['undo_stack'] = ['']
    if 'redo_stack' not in session:
        session['redo_stack'] = []
    return session['undo_stack'], session['redo_stack']

@app.route("/", methods=["GET", "POST"])
def index():
    undo_stack, redo_stack = get_stacks()
    text = undo_stack[-1]

    if request.method == "POST":
        action = request.form['action']
        if action == "save":
            new_text = request.form['text']
            if undo_stack[-1] != new_text:
                undo_stack.append(new_text)
                redo_stack.clear()
        elif action == "undo" and len(undo_stack) > 1:
            redo_stack.append(undo_stack.pop())
        elif action == "redo" and redo_stack:
            undo_stack.append(redo_stack.pop())
        session['undo_stack'] = undo_stack
        session['redo_stack'] = redo_stack
        text = undo_stack[-1]

    return render_template_string(HTML, text=text)

if __name__ == "__main__":
    app.run(debug=True)