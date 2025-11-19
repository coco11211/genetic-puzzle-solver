"""
Application icon generator for Genetic Puzzle Solver.
Creates a simple icon using PIL/Pillow.
"""

from PIL import Image, ImageDraw, ImageFont
import os


def create_app_icon(output_dir='resources'):
    """Create application icon."""
    os.makedirs(output_dir, exist_ok=True)

    # Create icon sizes for Windows
    sizes = [16, 32, 48, 64, 128, 256]

    for size in sizes:
        # Create image
        img = Image.new('RGBA', (size, size), (0, 0, 0, 0))
        draw = ImageDraw.Draw(img)

        # Draw DNA-like helix (representing genetic algorithm)
        # Background circle
        padding = size // 8
        draw.ellipse([padding, padding, size - padding, size - padding],
                     fill=(66, 135, 245, 255), outline=(33, 67, 122, 255), width=max(1, size // 32))

        # DNA helix representation
        center_x = size // 2
        num_points = max(3, size // 16)

        for i in range(num_points):
            y = padding + (i * (size - 2 * padding)) // (num_points - 1)
            x_offset = int((size // 6) * (i % 2))

            # Left strand
            x1 = center_x - x_offset - size // 16
            draw.ellipse([x1 - size // 32, y - size // 32, x1 + size // 32, y + size // 32],
                        fill=(255, 255, 255, 255))

            # Right strand
            x2 = center_x + x_offset + size // 16
            draw.ellipse([x2 - size // 32, y - size // 32, x2 + size // 32, y + size // 32],
                        fill=(255, 255, 255, 255))

            # Connecting line
            if i < num_points - 1:
                draw.line([x1, y, x2, y], fill=(200, 200, 255, 200), width=max(1, size // 64))

        # Save
        img.save(os.path.join(output_dir, f'icon_{size}.png'))

    # Create .ico file (Windows icon)
    try:
        images = [Image.open(os.path.join(output_dir, f'icon_{s}.png')) for s in sizes]
        images[0].save(
            os.path.join(output_dir, 'app_icon.ico'),
            format='ICO',
            sizes=[(s, s) for s in sizes]
        )
        print(f"Icon created successfully at {os.path.join(output_dir, 'app_icon.ico')}")
    except Exception as e:
        print(f"Warning: Could not create .ico file: {e}")
        print("Individual PNG icons have been created.")


def create_splash_screen(output_dir='resources'):
    """Create splash screen image."""
    os.makedirs(output_dir, exist_ok=True)

    # Create splash screen
    width, height = 600, 400
    img = Image.new('RGBA', (width, height), (255, 255, 255, 255))
    draw = ImageDraw.Draw(img)

    # Background gradient effect (simplified)
    for y in range(height):
        color_value = int(255 - (y / height) * 50)
        draw.rectangle([0, y, width, y + 1], fill=(color_value, color_value, 255, 255))

    # Title text
    title_text = "Genetic Puzzle Solver"
    subtitle_text = "Windows 11 Edition"
    version_text = "Version 1.0.0"

    try:
        # Try to use a nice font
        font_large = ImageFont.truetype("arial.ttf", 48)
        font_medium = ImageFont.truetype("arial.ttf", 24)
        font_small = ImageFont.truetype("arial.ttf", 16)
    except:
        # Fallback to default font
        font_large = ImageFont.load_default()
        font_medium = ImageFont.load_default()
        font_small = ImageFont.load_default()

    # Draw centered text
    bbox = draw.textbbox((0, 0), title_text, font=font_large)
    text_width = bbox[2] - bbox[0]
    x = (width - text_width) // 2
    y = height // 3

    # Shadow effect
    draw.text((x + 2, y + 2), title_text, fill=(0, 0, 0, 128), font=font_large)
    draw.text((x, y), title_text, fill=(33, 67, 122, 255), font=font_large)

    # Subtitle
    bbox = draw.textbbox((0, 0), subtitle_text, font=font_medium)
    text_width = bbox[2] - bbox[0]
    x = (width - text_width) // 2
    y = height // 2
    draw.text((x, y), subtitle_text, fill=(66, 135, 245, 255), font=font_medium)

    # Version
    bbox = draw.textbbox((0, 0), version_text, font=font_small)
    text_width = bbox[2] - bbox[0]
    x = (width - text_width) // 2
    y = height - 50
    draw.text((x, y), version_text, fill=(100, 100, 100, 255), font=font_small)

    # Save
    img.save(os.path.join(output_dir, 'splash.png'))
    print(f"Splash screen created at {os.path.join(output_dir, 'splash.png')}")


if __name__ == '__main__':
    create_app_icon()
    create_splash_screen()
