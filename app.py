from flask import Flask, render_template, Response, jsonify
from gesture_captcha import (
    generate_frame, start_camera, get_current_gesture,
    set_new_gesture, detection_state
)
import random

app = Flask(__name__)

GESTURES = [
    'raise_right_hand',
    'raise_left_hand',
    'raise_both_hands',
    'turn_head_left',
    'turn_head_right'
]

set_new_gesture(random.choice(GESTURES))

@app.route('/')
def home():
    return render_template('captcha.html', gesture=get_current_gesture())

@app.route('/video_feed')
def video_feed():
    start_camera()
    return Response(generate_frame(), mimetype='multipart/x-mixed-replace; boundary=frame')

@app.route('/gesture_status')
def gesture_status():
    return jsonify({"detected": detection_state["persistent_detection"]})

@app.route('/next')
def next_gesture():
    set_new_gesture(random.choice(GESTURES))
    return render_template('captcha.html', gesture=get_current_gesture())

if __name__ == '__main__':
    app.run(debug=True)
