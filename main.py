import os
from flask import Flask, render_template, jsonify, request

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/api/status')
def get_status():
    # Fetch GAE environment variables
    status_data = {
        "project_id": os.environ.get('GOOGLE_CLOUD_PROJECT', 'local-development'),
        "service": os.environ.get('GAE_SERVICE', 'default'),
        "version": os.environ.get('GAE_VERSION', 'v1'),
        "runtime": "Python 3.11",
        "status": "Ready",
        "region": os.environ.get('GAE_ENV', 'standard')
    }
    return jsonify(status_data)

@app.route('/api/action', methods=['POST'])
def run_action():
    data = request.json
    action_type = data.get('action', 'ping')
    return jsonify({
        "message": f"Action '{action_type}' processed successfully!",
        "timestamp": os.popen('date').read().strip()
    })

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080, debug=True)
