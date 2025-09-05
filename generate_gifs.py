from PIL import Image, ImageDraw, ImageFont
import os
import math

def create_gradient_background(width, height, color1, color2):
    """Create a gradient background matching website colors"""
    img = Image.new('RGBA', (width, height), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    
    for y in range(height):
        ratio = y / height
        r = int(color1[0] * (1 - ratio) + color2[0] * ratio)
        g = int(color1[1] * (1 - ratio) + color2[1] * ratio)
        b = int(color1[2] * (1 - ratio) + color2[2] * ratio)
        a = int(color1[3] * (1 - ratio) + color2[3] * ratio)
        draw.line([(0, y), (width, y)], fill=(r, g, b, a))
    
    return img

def draw_realistic_hand(draw, x, y, size, rotation=0, is_right=True):
    """Draw a realistic hand shape with proper anatomy"""
    # Hand base (palm) - more realistic shape
    palm_width = size // 2
    palm_height = size // 3
    
    # Create palm as rounded rectangle
    palm_points = [
        (x - palm_width//2, y - palm_height//2),
        (x + palm_width//2, y - palm_height//2),
        (x + palm_width//2 + size//8, y + palm_height//2),
        (x - palm_width//2 + size//8, y + palm_height//2)
    ]
    
    # Draw palm with skin color
    skin_color = (255, 200, 150, 220)
    draw.polygon(palm_points, fill=skin_color, outline=(200, 150, 100, 255), width=2)
    
    # Fingers with realistic proportions
    finger_length = size // 2
    finger_width = size // 10
    
    # Thumb
    thumb_x = x - palm_width//2 + size//8
    thumb_y = y - palm_height//3
    thumb_angle = -30 if is_right else 30
    draw_finger(draw, thumb_x, thumb_y, finger_length//2, finger_width, thumb_angle, skin_color)
    
    # Index finger
    index_x = x + palm_width//2 - size//8
    index_y = y - palm_height//3
    draw_finger(draw, index_x, index_y, finger_length, finger_width, 0, skin_color)
    
    # Middle finger
    middle_x = x + palm_width//2 - size//16
    middle_y = y - palm_height//4
    draw_finger(draw, middle_x, middle_y, finger_length + size//16, finger_width, 0, skin_color)
    
    # Ring finger
    ring_x = x + palm_width//2 - size//8
    ring_y = y + palm_height//6
    draw_finger(draw, ring_x, ring_y, finger_length - size//16, finger_width, 0, skin_color)
    
    # Pinky
    pinky_x = x + palm_width//2 - size//4
    pinky_y = y + palm_height//3
    draw_finger(draw, pinky_x, pinky_y, finger_length - size//8, finger_width, 0, skin_color)

def draw_finger(draw, x, y, length, width, angle, color):
    """Draw a realistic finger"""
    # Convert angle to radians
    angle_rad = math.radians(angle)
    
    # Calculate finger end points
    end_x = x + length * math.cos(angle_rad)
    end_y = y + length * math.sin(angle_rad)
    
    # Draw finger as rounded rectangle
    points = [
        (x - width//2, y - width//2),
        (end_x - width//2, end_y - width//2),
        (end_x + width//2, end_y + width//2),
        (x + width//2, y + width//2)
    ]
    
    draw.polygon(points, fill=color, outline=(200, 150, 100, 255), width=1)

def draw_realistic_head(draw, x, y, size, rotation=0):
    """Draw a realistic head shape"""
    # Head base - more realistic oval
    head_width = size // 2
    head_height = size // 1.8
    
    # Create head as ellipse
    head_bbox = [x - head_width//2, y - head_height//2, x + head_width//2, y + head_height//2]
    skin_color = (255, 200, 150, 220)
    draw.ellipse(head_bbox, fill=skin_color, outline=(200, 150, 100, 255), width=2)
    
    # Eyes with more realistic positioning
    eye_width = size // 15
    eye_height = size // 20
    eye_y = y - head_height//4
    
    # Left eye
    left_eye_x = x - head_width//4
    left_eye_bbox = [left_eye_x - eye_width//2, eye_y - eye_height//2, 
                     left_eye_x + eye_width//2, eye_y + eye_height//2]
    draw.ellipse(left_eye_bbox, fill=(255, 255, 255, 255))
    
    # Right eye
    right_eye_x = x + head_width//4
    right_eye_bbox = [right_eye_x - eye_width//2, eye_y - eye_height//2, 
                      right_eye_x + eye_width//2, eye_y + eye_height//2]
    draw.ellipse(right_eye_bbox, fill=(255, 255, 255, 255))
    
    # Pupils
    pupil_size = eye_width // 3
    draw.ellipse([left_eye_x - pupil_size//2, eye_y - pupil_size//2, 
                  left_eye_x + pupil_size//2, eye_y + pupil_size//2], 
                 fill=(0, 0, 0, 255))
    draw.ellipse([right_eye_x - pupil_size//2, eye_y - pupil_size//2, 
                  right_eye_x + pupil_size//2, eye_y + pupil_size//2], 
                 fill=(0, 0, 0, 255))
    
    # Nose
    nose_x = x
    nose_y = y
    nose_size = size // 25
    draw.ellipse([nose_x - nose_size//2, nose_y - nose_size//2, 
                  nose_x + nose_size//2, nose_y + nose_size//2], 
                 fill=(255, 150, 100, 255))
    
    # Mouth
    mouth_width = head_width // 4
    mouth_height = head_height // 12
    mouth_y = y + head_height//6
    draw.ellipse([x - mouth_width//2, mouth_y - mouth_height//2, 
                  x + mouth_width//2, mouth_y + mouth_height//2], 
                 fill=(255, 100, 100, 255))

def add_glow_effect(img, color, intensity=20):
    """Add a glow effect to the image"""
    from PIL import ImageFilter
    
    glow = img.copy()
    glow = glow.filter(ImageFilter.BLUR)
    
    # Create a new image with glow
    result = Image.new('RGBA', img.size, (0, 0, 0, 0))
    result.paste(glow, (0, 0), glow)
    result.paste(img, (0, 0), img)
    
    return result

def create_gesture_gif(gesture_name, frames_data, output_path):
    """Create a realistic animated GIF for a gesture with website color scheme"""
    
    frames = []
    width, height = 120, 120
    
    # Website color scheme
    primary_blue = (59, 130, 246)  # #3b82f6
    secondary_blue = (29, 78, 216)  # #1d4ed8
    accent_blue = (37, 99, 235)  # #2563eb
    
    for i, frame_data in enumerate(frames_data):
        # Create gradient background matching website
        bg = create_gradient_background(width, height, 
                                      (*primary_blue, 30), (*secondary_blue, 30))
        
        # Create main image
        img = Image.new('RGBA', (width, height), (0, 0, 0, 0))
        draw = ImageDraw.Draw(img)
        
        # Add subtle background pattern
        for j in range(0, width, 20):
            for k in range(0, height, 20):
                draw.ellipse([j, k, j+2, k+2], fill=(255, 255, 255, 20))
        
        # Draw gesture based on type
        if gesture_name == "raise_right_hand":
            x = 60 + frame_data.get('x_offset', 0)
            y = 60 + frame_data.get('y_offset', 0)
            rotation = frame_data.get('rotation', 0)
            
            # Draw realistic hand
            draw_realistic_hand(draw, x, y, 50, rotation, True)
            
            # Add motion lines
            if frame_data.get('y_offset', 0) < 0:
                for line_y in range(int(y + 25), int(y + 45), 5):
                    draw.line([(x-20, line_y), (x+20, line_y)], 
                             fill=(*primary_blue, 150), width=2)
            
        elif gesture_name == "raise_left_hand":
            x = 60 + frame_data.get('x_offset', 0)
            y = 60 + frame_data.get('y_offset', 0)
            rotation = frame_data.get('rotation', 0)
            
            draw_realistic_hand(draw, x, y, 50, rotation, False)
            
            # Add motion lines
            if frame_data.get('y_offset', 0) < 0:
                for line_y in range(int(y + 25), int(y + 45), 5):
                    draw.line([(x-20, line_y), (x+20, line_y)], 
                             fill=(*primary_blue, 150), width=2)
            
        elif gesture_name == "raise_both_hands":
            y = 60 + frame_data.get('y_offset', 0)
            
            # Left hand
            draw_realistic_hand(draw, 35, y, 45, 0, False)
            # Right hand
            draw_realistic_hand(draw, 85, y, 45, 0, True)
            
            # Add motion lines for both hands
            if frame_data.get('y_offset', 0) < 0:
                for line_y in range(int(y + 25), int(y + 45), 5):
                    draw.line([(15, line_y), (55, line_y)], 
                             fill=(*primary_blue, 150), width=2)
                    draw.line([(65, line_y), (105, line_y)], 
                             fill=(*primary_blue, 150), width=2)
            
        elif gesture_name == "turn_head_left":
            head_x = 60 + frame_data.get('x_offset', 0)
            head_y = 60
            rotation = frame_data.get('rotation', 0)
            
            draw_realistic_head(draw, head_x, head_y, 60, rotation)
            
            # Add motion lines
            if frame_data.get('x_offset', 0) < 0:
                for line_x in range(int(head_x + 30), int(head_x + 50), 5):
                    draw.line([(line_x, head_y-20), (line_x, head_y+20)], 
                             fill=(*primary_blue, 150), width=2)
            
        elif gesture_name == "turn_head_right":
            head_x = 60 + frame_data.get('x_offset', 0)
            head_y = 60
            rotation = frame_data.get('rotation', 0)
            
            draw_realistic_head(draw, head_x, head_y, 60, rotation)
            
            # Add motion lines
            if frame_data.get('x_offset', 0) > 0:
                for line_x in range(int(head_x - 50), int(head_x - 30), 5):
                    draw.line([(line_x, head_y-20), (line_x, head_y+20)], 
                             fill=(*primary_blue, 150), width=2)
        
        # Add glow effect with website colors
        img = add_glow_effect(img, primary_blue, 100)
        
        # Composite with background
        final_img = Image.alpha_composite(bg, img)
        frames.append(final_img)
    
    # Save as GIF with better quality
    if frames:
        frames[0].save(
            output_path,
            save_all=True,
            append_images=frames[1:],
            duration=150,  # Faster animation
            loop=0,
            optimize=True,
            quality=95
        )
        print(f"Created realistic {output_path}")

def main():
    """Generate all realistic gesture GIFs with website color scheme"""
    
    # Enhanced animation frames with smoother motion
    gestures = {
        "raise_right_hand": [
            {"y_offset": 0, "rotation": 0},
            {"y_offset": -2, "rotation": 5},
            {"y_offset": -4, "rotation": 10},
            {"y_offset": -6, "rotation": 15},
            {"y_offset": -8, "rotation": 20},
            {"y_offset": -10, "rotation": 25},
            {"y_offset": -8, "rotation": 20},
            {"y_offset": -6, "rotation": 15},
            {"y_offset": -4, "rotation": 10},
            {"y_offset": -2, "rotation": 5},
            {"y_offset": 0, "rotation": 0},
        ],
        "raise_left_hand": [
            {"y_offset": 0, "rotation": 0},
            {"y_offset": -2, "rotation": -5},
            {"y_offset": -4, "rotation": -10},
            {"y_offset": -6, "rotation": -15},
            {"y_offset": -8, "rotation": -20},
            {"y_offset": -10, "rotation": -25},
            {"y_offset": -8, "rotation": -20},
            {"y_offset": -6, "rotation": -15},
            {"y_offset": -4, "rotation": -10},
            {"y_offset": -2, "rotation": -5},
            {"y_offset": 0, "rotation": 0},
        ],
        "raise_both_hands": [
            {"y_offset": 0},
            {"y_offset": -2},
            {"y_offset": -4},
            {"y_offset": -6},
            {"y_offset": -8},
            {"y_offset": -10},
            {"y_offset": -8},
            {"y_offset": -6},
            {"y_offset": -4},
            {"y_offset": -2},
            {"y_offset": 0},
        ],
        "turn_head_left": [
            {"x_offset": 0, "rotation": 0},
            {"x_offset": -3, "rotation": -5},
            {"x_offset": -6, "rotation": -10},
            {"x_offset": -9, "rotation": -15},
            {"x_offset": -12, "rotation": -20},
            {"x_offset": -15, "rotation": -25},
            {"x_offset": -12, "rotation": -20},
            {"x_offset": -9, "rotation": -15},
            {"x_offset": -6, "rotation": -10},
            {"x_offset": -3, "rotation": -5},
            {"x_offset": 0, "rotation": 0},
        ],
        "turn_head_right": [
            {"x_offset": 0, "rotation": 0},
            {"x_offset": 3, "rotation": 5},
            {"x_offset": 6, "rotation": 10},
            {"x_offset": 9, "rotation": 15},
            {"x_offset": 12, "rotation": 20},
            {"x_offset": 15, "rotation": 25},
            {"x_offset": 12, "rotation": 20},
            {"x_offset": 9, "rotation": 15},
            {"x_offset": 6, "rotation": 10},
            {"x_offset": 3, "rotation": 5},
            {"x_offset": 0, "rotation": 0},
        ],
    }
    
    # Create static directory if it doesn't exist
    static_dir = "static"
    if not os.path.exists(static_dir):
        os.makedirs(static_dir)
    
    # Generate each realistic gesture GIF
    for gesture_name, frames_data in gestures.items():
        output_path = os.path.join(static_dir, f"{gesture_name}.gif")
        create_gesture_gif(gesture_name, frames_data, output_path)
    
    print("All realistic gesture GIFs have been generated with website color scheme!")

if __name__ == "__main__":
    main() 