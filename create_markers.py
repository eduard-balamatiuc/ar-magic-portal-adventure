#!/usr/bin/env python3
"""
Create AR marker images for Magic Portal Adventure
Generates circle, triangle, and square markers with high contrast and distinctive features
"""

import numpy as np
from PIL import Image, ImageDraw, ImageFont
import os

def create_circle_marker():
    """Create a circle-based marker with additional features for better tracking"""
    size = 512
    img = Image.new('RGB', (size, size), 'white')
    draw = ImageDraw.Draw(img)

    # Main circle (black)
    center = size // 2
    radius = 180
    draw.ellipse([center-radius, center-radius, center+radius, center+radius],
                fill='black', outline='black', width=5)

    # Inner circle (white)
    inner_radius = 120
    draw.ellipse([center-inner_radius, center-inner_radius, center+inner_radius, center+inner_radius],
                fill='white', outline='white')

    # Small circles for features
    feature_radius = 25
    positions = [(center-80, center-80), (center+80, center-80),
                (center+80, center+80), (center-80, center+80)]

    for i, pos in enumerate(positions):
        color = 'black' if i % 2 == 0 else 'white'
        draw.ellipse([pos[0]-feature_radius, pos[1]-feature_radius,
                     pos[0]+feature_radius, pos[1]+feature_radius],
                    fill=color, outline='black', width=2)

    # Center dot
    center_radius = 15
    draw.ellipse([center-center_radius, center-center_radius,
                 center+center_radius, center+center_radius],
                fill='black', outline='black')

    # Border for better detection
    draw.rectangle([0, 0, size-1, size-1], outline='black', width=8)

    return img

def create_triangle_marker():
    """Create a triangle-based marker with additional features"""
    size = 512
    img = Image.new('RGB', (size, size), 'white')
    draw = ImageDraw.Draw(img)

    center = size // 2

    # Main triangle (black)
    triangle_size = 200
    triangle_points = [
        (center, center - triangle_size),  # top
        (center - triangle_size * 0.866, center + triangle_size * 0.5),  # bottom left
        (center + triangle_size * 0.866, center + triangle_size * 0.5)   # bottom right
    ]
    draw.polygon(triangle_points, fill='black', outline='black')

    # Inner triangle (white)
    inner_size = 120
    inner_triangle_points = [
        (center, center - inner_size),
        (center - inner_size * 0.866, center + inner_size * 0.5),
        (center + inner_size * 0.866, center + inner_size * 0.5)
    ]
    draw.polygon(inner_triangle_points, fill='white', outline='white')

    # Corner squares for features
    square_size = 30
    corners = [
        (50, 50), (size-80, 50), (center-15, size-80)
    ]

    for i, corner in enumerate(corners):
        color = 'black' if i % 2 == 0 else 'gray'
        draw.rectangle([corner[0], corner[1], corner[0]+square_size, corner[1]+square_size],
                      fill=color, outline='black', width=2)

    # Center triangle
    tiny_size = 20
    tiny_triangle_points = [
        (center, center - tiny_size),
        (center - tiny_size * 0.866, center + tiny_size * 0.5),
        (center + tiny_size * 0.866, center + tiny_size * 0.5)
    ]
    draw.polygon(tiny_triangle_points, fill='black', outline='black')

    # Border
    draw.rectangle([0, 0, size-1, size-1], outline='black', width=8)

    return img

def create_square_marker():
    """Create a square-based marker with additional features"""
    size = 512
    img = Image.new('RGB', (size, size), 'white')
    draw = ImageDraw.Draw(img)

    center = size // 2

    # Main square (black)
    square_size = 200
    draw.rectangle([center-square_size, center-square_size,
                   center+square_size, center+square_size],
                  fill='black', outline='black')

    # Inner square (white)
    inner_size = 120
    draw.rectangle([center-inner_size, center-inner_size,
                   center+inner_size, center+inner_size],
                  fill='white', outline='white')

    # Diamond pattern inside
    diamond_points = [
        (center, center - 60),  # top
        (center + 60, center),  # right
        (center, center + 60),  # bottom
        (center - 60, center)   # left
    ]
    draw.polygon(diamond_points, fill='black', outline='black')

    # Corner circles for features
    circle_radius = 20
    corner_positions = [
        (80, 80), (size-80, 80), (size-80, size-80), (80, size-80)
    ]

    for i, pos in enumerate(corner_positions):
        color = 'black' if i % 2 == 0 else 'gray'
        draw.ellipse([pos[0]-circle_radius, pos[1]-circle_radius,
                     pos[0]+circle_radius, pos[1]+circle_radius],
                    fill=color, outline='black', width=2)

    # Center square
    tiny_size = 15
    draw.rectangle([center-tiny_size, center-tiny_size,
                   center+tiny_size, center+tiny_size],
                  fill='white', outline='black', width=2)

    # Border
    draw.rectangle([0, 0, size-1, size-1], outline='black', width=8)

    return img

def main():
    """Generate all marker images"""
    print("Creating AR marker images...")

    # Create markers
    circle_marker = create_circle_marker()
    triangle_marker = create_triangle_marker()
    square_marker = create_square_marker()

    # Save markers
    circle_marker.save('circle_marker.png')
    triangle_marker.save('triangle_marker.png')
    square_marker.save('square_marker.png')

    print("✅ Created marker images:")
    print("  - circle_marker.png (Portal 1)")
    print("  - triangle_marker.png (Portal 2)")
    print("  - square_marker.png (Portal 3)")
    print("\nNext: Upload these to NFT Marker Creator at:")
    print("https://carnaux.github.io/NFT-Marker-Creator/#/")

if __name__ == "__main__":
    main()