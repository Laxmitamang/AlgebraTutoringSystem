import sys
import errno
from flask import Flask

app = Flask(__name__)

# Add error handling for broken pipes
@app.after_request
def after_request(response):
    """Ignore broken pipe errors."""
    try:
        return response
    except IOError as e:
        if e.errno == errno.EPIPE:
            # Broken pipe - client disconnected
            sys.stderr.write("Client disconnected\n")
    return response

from flask import Flask, render_template, request, jsonify, send_from_directory
import json
import os

app = Flask(__name__)


# Add CORS headers to allow all origins (for local development)
@app.after_request
def after_request(response):
    response.headers.add('Access-Control-Allow-Origin', '*')
    response.headers.add('Access-Control-Allow-Headers', 'Content-Type,Authorization')
    response.headers.add('Access-Control-Allow-Methods', 'GET,PUT,POST,DELETE,OPTIONS')
    return response


# Load problems from JSON
def load_problems():
    try:
        with open('algebra_problems.json', 'r') as f:
            data = json.load(f)
        return data.get('topics', {})
    except Exception as e:
        print(f"Error loading problems: {e}")
        return {}


problems = load_problems()


@app.route('/')
def index():
    print(f"Serving index page with topics: {list(problems.keys())}")
    return render_template('tutor.html', topics=list(problems.keys()))


# Serve static files if needed
@app.route('/static/<path:filename>')
def serve_static(filename):
    return send_from_directory('static', filename)


@app.route('/get_problem')
def get_problem():
    topic = request.args.get('topic')
    index = int(request.args.get('index', 0))

    print(f"Getting problem for topic: {topic}, index: {index}")

    if topic in problems:
        topic_problems = problems[topic]
        if 0 <= index < len(topic_problems):
            return jsonify({
                'problem': topic_problems[index]['problem'],
                'hint': topic_problems[index]['hint'],
                'total': len(topic_problems),
                'index': index
            })
    return jsonify({'error': 'Problem not found'})


@app.route('/check_answer')
def check_answer():
    topic = request.args.get('topic')
    index = int(request.args.get('index', 0))
    user_answer = request.args.get('answer', '').strip()

    print(f"Checking answer for topic: {topic}, index: {index}, answer: {user_answer}")

    if topic in problems:
        topic_problems = problems[topic]
        if 0 <= index < len(topic_problems):
            correct_answer = str(topic_problems[index]['answer']).strip()
            print(f"Correct answer: {correct_answer}")
            if user_answer == correct_answer:
                return jsonify({'result': 'correct', 'message': '✅ Correct! Well done!'})
            else:
                return jsonify({'result': 'incorrect', 'message': '❌ Incorrect. Try again!'})

    return jsonify({'result': 'error', 'message': 'Could not check answer'})


@app.route('/get_topics')
def get_topics():
    return jsonify({'topics': list(problems.keys())})


if __name__ == '__main__':
    print("=" * 50)
    print("Algebra Web Tutor Starting...")
    print("=" * 50)
    print(f"Current directory: {os.getcwd()}")
    print(f"Files in directory: {os.listdir('.')}")
    if 'templates' in os.listdir('.'):
        print(f"Files in templates: {os.listdir('templates')}")
    print(f"Loaded topics: {list(problems.keys())}")
    for topic, probs in problems.items():
        print(f"  - {topic}: {len(probs)} problems")
    print("=" * 50)
    print("Open your browser and go to: http://127.0.0.1:5000")
    print("=" * 50)
    app.run(debug=True, host='127.0.0.1', port=5000, threaded=True)