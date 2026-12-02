from PIL import Image, ImageDraw, ImageFont
import numpy as np
import os

def create_birthday_gif(name, output_filename="birthday.gif"):
    """
    Create a simple animated birthday GIF
    """
    frames = []
    width, height = 400, 300
    colors = ['#FF6B6B', '#4ECDC4', '#45B7D1', '#96CEB4', '#FFEAA7']
    
    # Try to use a nice font, fall back to default if not available
    try:
        font = ImageFont.truetype("arial.ttf", 30)
        small_font = ImageFont.truetype("arial.ttf", 20)
    except:
        font = ImageFont.load_default()
        small_font = ImageFont.load_default()
    
    for i in range(10):  # Create 10 frames
        # Create new image
        img = Image.new('RGB', (width, height), color=colors[i % len(colors)])
        draw = ImageDraw.Draw(img)
        
        # Draw text
        text1 = f"Happy Birthday"
        text2 = f"{name}!"
        
        # Get text size for centering
        text1_bbox = draw.textbbox((0, 0), text1, font=font)
        text2_bbox = draw.textbbox((0, 0), text2, font=font)
        
        text1_width = text1_bbox[2] - text1_bbox[0]
        text2_width = text2_bbox[2] - text2_bbox[0]
        
        # Add some bounce effect
        y_offset = abs(5 - (i % 10))
        
        # Draw text
        draw.text(((width - text1_width) // 2, height//3 - 30 + y_offset), 
                  text1, fill='white', font=font)
        draw.text(((width - text2_width) // 2, height//2 + y_offset), 
                  text2, fill='white', font=font)
        
        # Add some decorations
        draw.ellipse([50, 200, 80, 230], fill='yellow', outline='orange')
        draw.ellipse([300, 200, 330, 230], fill='yellow', outline='orange')
        
        # Add stars
        for s in range(5):
            x = 50 + (i * 30 + s * 60) % 300
            y = 30 + s * 40
            draw.polygon([(x, y-10), (x+5, y), (x, y+10), (x-5, y)], fill='gold')
        
        frames.append(img)
    
    # Save as GIF
    frames[0].save(
        output_filename,
        save_all=True,
        append_images=frames[1:],
        duration=200,  # milliseconds per frame
        loop=0  # 0 means loop forever
    )
    print(f"Birthday GIF saved as {output_filename}")

# Usage
#create_birthday_gif("Alex")