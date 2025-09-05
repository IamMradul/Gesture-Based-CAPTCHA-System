# Gesture-Based CAPTCHA System

A web-based CAPTCHA system that uses computer vision and pose detection to verify human users through gesture recognition. Instead of traditional text-based CAPTCHAs, users complete verification by performing specific body gestures in front of their camera.

## Features

- **Real-time Gesture Detection**: Uses MediaPipe pose estimation for accurate body pose tracking
- **Multiple Gesture Types**: Supports 5 different gestures for verification
- **Web Interface**: Clean Flask-based web application with live video feed
- **Audio Feedback**: Plays success sound when gesture is correctly detected
- **Attempt Logging**: SQLite database to track verification attempts
- **Responsive Design**: Works across different devices with camera access

## Supported Gestures

1. **Raise Right Hand** - Lift your right hand above shoulder level
2. **Raise Left Hand** - Lift your left hand above shoulder level  
3. **Raise Both Hands** - Lift both hands above shoulder level
4. **Turn Head Left** - Turn your head to the left side
5. **Turn Head Right** - Turn your head to the right side

## Prerequisites

- Python 3.7+
- Webcam/Camera access
- Modern web browser with camera permissions

## Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/gesture-captcha.git
   cd gesture-captcha
   ```

2. **Install required packages**
   ```bash
   pip install flask opencv-python mediapipe pygame
   ```

3. **Add success sound file**
   - Place your success sound file (`success.mp3`) in the `static/` directory
   - Update the path in `gesture_captcha.py` if needed

4. **Create templates directory**
   - Ensure you have a `templates/` folder with `captcha.html`

## Project Structure

```
gesture-captcha/
├── app.py                 # Main Flask application
├── gesture_captcha.py     # Gesture detection and camera handling
├── static/
│   └── success.mp3       # Success sound effect
|   └── Some Gif files
├── templates/
│   └── captcha.html      # Web interface template
├── captcha.db            # SQLite database (auto-generated)
└── README.md
└── gesture_animations.html
```

## Usage

1. **Start the application**
   ```bash
   python app.py
   ```

2. **Open your browser**
   - Navigate to `http://localhost:5000`
   - Allow camera permissions when prompted

3. **Complete the gesture**
   - The system will display a random gesture to perform
   - Position yourself in front of the camera
   - Perform the requested gesture until you see "✅ Correct Gesture!"
   - The system will automatically proceed after successful detection

4. **Try another gesture**
   - Click "Next" to get a new random gesture challenge

## API Endpoints

- `GET /` - Main CAPTCHA page with current gesture challenge
- `GET /video_feed` - Live camera feed with pose detection overlay
- `GET /gesture_status` - JSON endpoint returning current detection status
- `GET /next` - Generate new gesture challenge and reload page

## How It Works

### Pose Detection
- Uses Google's MediaPipe library for real-time pose estimation
- Tracks key body landmarks (shoulders, elbows, wrists, nose)
- Calculates relative positions to determine gesture completion

### Gesture Recognition Logic
- **Hand Raising**: Compares wrist position relative to elbow and shoulder
- **Head Turning**: Analyzes nose position relative to shoulder midpoint
- **Thresholds**: Uses pixel-based thresholds for reliable detection

### Verification Flow
1. Random gesture is selected and displayed to user
2. Camera captures real-time video feed
3. MediaPipe processes each frame for pose landmarks
4. Custom logic checks if current pose matches required gesture
5. Success triggers audio feedback and logs attempt
6. System resets for next verification

## Configuration

### Gesture Sensitivity
Modify detection thresholds in `gesture_captcha.py`:
```python
# Hand raising sensitivity (pixels above elbow/shoulder)
if rw[1] < re[1] - 40 and rw[1] < rs[1] - 20:

# Head turning sensitivity (percentage of shoulder width)
if nose[0] > shoulder_mid + 0.3 * shoulder_width:
```

### MediaPipe Settings
Adjust pose detection confidence:
```python
pose = mp_pose.Pose(min_detection_confidence=0.7)
```

## Database Schema

The SQLite database logs all verification attempts:
```sql
CREATE TABLE attempts (
    timestamp TEXT,
    gesture TEXT
);
```

## Security Considerations

- **Liveness Detection**: Real-time gesture requirements prevent static image attacks
- **Randomization**: Random gesture selection prevents predictable patterns
- **Accessibility**: Consider adding alternative verification methods for users with mobility limitations

## Troubleshooting

### Camera Issues
- Ensure camera permissions are granted in browser
- Check if camera is being used by other applications
- Verify camera index (change from 0 to 1 if needed)

### Detection Problems
- Ensure good lighting conditions
- Position yourself fully in frame
- Move slowly and hold gestures for clear detection
- Check MediaPipe detection confidence settings

### Performance Issues
- Close other applications using camera/CPU
- Reduce video resolution if needed
- Consider adjusting MediaPipe model complexity

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/new-gesture`)
3. Commit changes (`git commit -am 'Add new gesture type'`)
4. Push to branch (`git push origin feature/new-gesture`)
5. Create Pull Request

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Acknowledgments

- **MediaPipe** - Google's framework for building perception pipelines
- **OpenCV** - Computer vision library for image processing
- **Flask** - Lightweight web framework for Python

## Future Enhancements

- [ ] Add more gesture types (thumbs up, peace sign, etc.)
- [ ] Implement difficulty levels with gesture combinations
- [ ] Add mobile app version
- [ ] Include accessibility alternatives
- [ ] Add gesture training mode for better accuracy
- [ ] Implement anti-spoofing measures