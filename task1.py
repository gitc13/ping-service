from flask import Flask, request, jsonify, render_template_string
import os

app = Flask(__name__)

# HTML template for the web interface
HTML_TEMPLATE = '''
<!DOCTYPE html>
<html>
<head>
    <title>Ping Service</title>
    <style>
        body {
            font-family: Arial, sans-serif;
            max-width: 800px;
            margin: 50px auto;
            padding: 20px;
            background-color: #f5f5f5;
        }
        .container {
            background-color: white;
            padding: 30px;
            border-radius: 10px;
            box-shadow: 0 2px 10px rgba(0,0,0,0.1);
        }
        h1 {
            color: #333;
            text-align: center;
        }
        .form-group {
            margin-bottom: 20px;
        }
        label {
            display: block;
            margin-bottom: 5px;
            font-weight: bold;
            color: #555;
        }
        input[type="text"] {
            width: 100%;
            padding: 10px;
            border: 2px solid #ddd;
            border-radius: 5px;
            font-size: 16px;
            box-sizing: border-box;
        }
        input[type="submit"] {
            background-color: #007bff;
            color: white;
            padding: 12px 30px;
            border: none;
            border-radius: 5px;
            cursor: pointer;
            font-size: 16px;
        }
        input[type="submit"]:hover {
            background-color: #0056b3;
        }
        .result-box {
            margin-top: 20px;
            padding: 15px;
            background-color: #f8f9fa;
            border: 1px solid #e9ecef;
            border-radius: 5px;
            min-height: 100px;
            font-family: monospace;
            font-size: 14px;
            white-space: pre-wrap;
            overflow-wrap: break-word;
        }
    </style>
</head>
<body>
    <div class="container">
        <h1>Ping Service</h1>
        <form method="POST" action="/">
            <div class="form-group">
                <label for="ip">IP Address or Hostname:</label>
                <input type="text" id="ip" name="ip" placeholder="e.g., 8.8.8.8 or google.com" value="{{ ip_value or '' }}" required>
            </div>
            <div class="form-group">
                <input type="submit" value="Ping">
            </div>
        </form>
        
        {% if result %}
        <div class="form-group">
            <label>Ping Result:</label>
            <div class="result-box">{{ result }}</div>
        </div>
        {% endif %}
    </div>
</body>
</html>
'''

@app.route('/', methods=['GET', 'POST'])
def home():
    if request.method == 'POST':
        ip = request.form.get('ip', '')
        
        if ip:
            # Perform ping command
            try:
                result = os.popen(f"ping -c 4 {ip}").read()
            except Exception as e:
                result = f"Error: {str(e)}"
        else:
            result = "Please provide an IP address or hostname."
            
        return render_template_string(HTML_TEMPLATE, result=result, ip_value=ip)
    
    # GET request - show the form
    return render_template_string(HTML_TEMPLATE)

@app.route('/ping', methods=['GET'])
def ping_api():
    ip = request.args.get('ip', '')

    # Vulnerable to command injection because user input is directly used without sanitization
    result = os.popen(f"ping -c 1 {ip}").read()

    return jsonify({"result": result})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5001, debug=True)
