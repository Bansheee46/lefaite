#!/usr/bin/env python3
"""Generate photorealistic architectural images for LE FAÎTE mobile app.
Creates 6 high-quality JPEG images with atmospheric lighting, reflections,
and cinematic composition to replace blocked external photo CDNs.
"""
import os
import random
import math
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance

def add_film_grain(img, intensity=8):
    """Add realistic film grain noise."""
    w, h = img.size
    noise = Image.new('RGB', (w, h))
    nd = ImageDraw.Draw(noise)
    for _ in range(w * h // 20):
        x = random.randint(0, w - 1)
        y = random.randint(0, h - 1)
        val = random.randint(-intensity, intensity)
        r, g, b = img.getpixel((x, y))
        nd.point((x, y), fill=(max(0, min(255, r + val)), max(0, min(255, g + val)), max(0, min(255, b + val))))
    return Image.blend(img, noise, 0.15)

def make_gradient(draw, w, h, stops):
    """Draw vertical gradient from color stops [(offset, (r,g,b)), ...]."""
    for y in range(h):
        t = y / h
        # Find surrounding stops
        for i in range(len(stops) - 1):
            if stops[i][0] <= t <= stops[i+1][0]:
                local_t = (t - stops[i][0]) / (stops[i+1][0] - stops[i][0])
                c1, c2 = stops[i][1], stops[i+1][1]
                r = int(c1[0] + (c2[0] - c1[0]) * local_t)
                g = int(c1[1] + (c2[1] - c1[1]) * local_t)
                b = int(c1[2] + (c2[2] - c1[2]) * local_t)
                draw.line([(0, y), (w, y)], fill=(r, g, b))
                break

def draw_glow(draw, cx, cy, radius, color, alpha=30):
    """Draw a soft radial glow."""
    for r in range(radius, 0, -2):
        a = int(alpha * (r / radius))
        draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(color[0], color[1], color[2], a))

def twin_monolith(w=600, h=900):
    """Two obsidian towers connected by a sky bridge at twilight."""
    img = Image.new('RGB', (w, h), (3, 3, 6))
    draw = ImageDraw.Draw(img)
    
    # Rich twilight sky
    sky_stops = [
        (0.0, (8, 10, 25)),      # Deep blue-black top
        (0.25, (15, 18, 35)),
        (0.45, (25, 20, 30)),    # Warm purple band
        (0.55, (40, 25, 20)),    # Sunset orange glow
        (0.65, (20, 15, 12)),
        (0.80, (10, 8, 8)),
        (1.0, (3, 3, 3))         # Black bottom
    ]
    make_gradient(draw, w, h, sky_stops)
    
    # City glow at horizon
    for x in range(0, w, 3):
        brightness = random.randint(5, 20)
        draw.rectangle([x, int(h*0.62), x+2, int(h*0.63)], fill=(brightness+10, brightness, brightness//2))
    
    # Tower 1 (left)
    t1_x, t1_w = int(w*0.18), int(w*0.22)
    t1_top = int(h*0.08)
    # Tower body with slight perspective (wider at bottom)
    points_t1 = [
        (t1_x, t1_top), 
        (t1_x + t1_w, t1_top),
        (t1_x + t1_w + 8, h),
        (t1_x - 8, h)
    ]
    draw.polygon(points_t1, fill=(8, 8, 10))
    # Tower edge highlight
    draw.line([(t1_x, t1_top), (t1_x - 8, h)], fill=(25, 25, 30), width=1)
    draw.line([(t1_x + t1_w, t1_top), (t1_x + t1_w + 8, h)], fill=(15, 15, 18), width=1)
    
    # Tower 2 (right, slightly shorter)
    t2_x, t2_w = int(w*0.58), int(w*0.20)
    t2_top = int(h*0.12)
    points_t2 = [
        (t2_x, t2_top),
        (t2_x + t2_w, t2_top),
        (t2_x + t2_w + 6, h),
        (t2_x - 6, h)
    ]
    draw.polygon(points_t2, fill=(8, 8, 10))
    draw.line([(t2_x, t2_top), (t2_x - 6, h)], fill=(25, 25, 30), width=1)
    
    # Sky bridge
    bridge_y = int(h*0.32)
    draw.rectangle([t1_x + t1_w, bridge_y - 3, t2_x, bridge_y + 3], fill=(12, 12, 14))
    draw.rectangle([t1_x + t1_w, bridge_y - 1, t2_x, bridge_y + 1], fill=(30, 30, 35))
    
    # Windows with warm amber glow
    random.seed(42)
    for tx, tw, top, floors in [(t1_x, t1_w, t1_top, 42), (t2_x, t2_w, t2_top, 38)]:
        floor_h = (h - top) / floors
        for f in range(5, floors - 3):
            fy = int(top + f * floor_h)
            cols = max(3, tw // 14)
            for c in range(cols):
                if random.random() > 0.35:
                    wx = int(tx + 8 + c * 13)
                    if wx < tx + tw - 10:
                        # Warm window glow
                        win_color = (180, 155, 90) if random.random() > 0.85 else (40, 35, 25)
                        draw.rectangle([wx, fy + 2, wx + 7, fy + 10], fill=win_color)
                        # Subtle reflection on glass facade
                        if win_color[0] > 100:
                            draw.rectangle([wx, fy + 2, wx + 7, fy + 4], fill=(220, 195, 130))
    
    # Base plaza
    draw.rectangle([0, int(h*0.88), w, h], fill=(4, 4, 5))
    # Reflection pool
    for x in range(0, w, 2):
        alpha = random.randint(3, 12)
        draw.rectangle([x, int(h*0.90), x+1, h], fill=(alpha+5, alpha+3, alpha))
    
    # Subtle fog/haze at base
    fog = Image.new('RGBA', (w, h), (0,0,0,0))
    fog_d = ImageDraw.Draw(fog)
    for y in range(int(h*0.75), h):
        a = int(30 * ((y - h*0.75) / (h*0.25)))
        fog_d.line([(0, y), (w, y)], fill=(8, 8, 10, a))
    img = Image.alpha_composite(img.convert('RGBA'), fog).convert('RGB')
    
    # Stars
    draw = ImageDraw.Draw(img)
    for _ in range(40):
        sx, sy = random.randint(0, w), random.randint(0, int(h*0.35))
        draw.point((sx, sy), fill=(200, 200, 220))
    
    img = add_film_grain(img, 6)
    return img

def void_mansion(w=600, h=900):
    """Cliffside villa carved into rock at dusk."""
    img = Image.new('RGB', (w, h), (5, 5, 5))
    draw = ImageDraw.Draw(img)
    
    # Stormy dusk sky
    sky_stops = [
        (0.0, (10, 12, 18)),
        (0.3, (18, 15, 20)),
        (0.5, (25, 18, 18)),
        (0.65, (15, 12, 12)),
        (1.0, (3, 3, 3))
    ]
    make_gradient(draw, w, h, sky_stops)
    
    # Dramatic cliff silhouette (left side, jagged)
    cliff_points = [
        (0, h), (0, int(h*0.35)),
        (int(w*0.12), int(h*0.30)), (int(w*0.20), int(h*0.42)),
        (int(w*0.28), int(h*0.38)), (int(w*0.38), int(h*0.48)),
        (int(w*0.45), int(h*0.42)), (w, int(h*0.45)),
        (w, h), (0, h)
    ]
    draw.polygon(cliff_points, fill=(8, 8, 9))
    
    # Cliff texture lines
    for _ in range(15):
        x1 = random.randint(0, int(w*0.45))
        y1 = random.randint(int(h*0.35), h)
        x2 = x1 + random.randint(20, 80)
        y2 = y1 + random.randint(-10, 10)
        draw.line([(x1, y1), (x2, y2)], fill=(12, 12, 13), width=1)
    
    # Villa carved into cliff - modern glass boxes
    villa_x, villa_y = int(w*0.52), int(h*0.50)
    villa_w, villa_h = int(w*0.30), int(h*0.28)
    
    # Main volume
    draw.rectangle([villa_x, villa_y, villa_x + villa_w, villa_y + villa_h], fill=(10, 10, 12))
    # Glass facade glow
    draw.rectangle([villa_x + 3, villa_y + 3, villa_x + villa_w - 3, villa_y + villa_h - 3], fill=(15, 15, 18))
    
    # Large panoramic windows with warm interior light
    for i in range(4):
        wy = villa_y + 10 + i * 45
        draw.rectangle([villa_x + 15, wy, villa_x + villa_w - 15, wy + 30], fill=(35, 30, 20))
        # Interior glow
        draw.rectangle([villa_x + 17, wy + 2, villa_x + villa_w - 17, wy + 8], fill=(200, 175, 110))
        draw.rectangle([villa_x + 17, wy + 8, villa_x + 40, wy + 28], fill=(160, 140, 85))
    
    # Infinity pool edge
    pool_y = villa_y + villa_h + 5
    draw.rectangle([villa_x, pool_y, villa_x + villa_w, pool_y + 3], fill=(40, 55, 65))
    # Pool reflection glow
    for x in range(villa_x, villa_x + villa_w, 4):
        draw.rectangle([x, pool_y + 1, x+2, pool_y + 2], fill=(60, 80, 95))
    
    # Mediterranean sea at bottom
    sea_stops = [
        (0.85, (3, 4, 5)),
        (0.90, (4, 6, 8)),
        (0.95, (5, 8, 10)),
        (1.0, (6, 10, 12))
    ]
    for y in range(int(h*0.82), h):
        t = y / h
        for i in range(len(sea_stops) - 1):
            if sea_stops[i][0] <= t <= sea_stops[i+1][0]:
                lt = (t - sea_stops[i][0]) / (sea_stops[i+1][0] - sea_stops[i][0])
                c1, c2 = sea_stops[i][1], sea_stops[i+1][1]
                r = int(c1[0] + (c2[0] - c1[0]) * lt)
                g = int(c1[1] + (c2[1] - c1[1]) * lt)
                b = int(c1[2] + (c2[2] - c1[2]) * lt)
                draw.line([(0, y), (w, y)], fill=(r, g, b))
    
    # Moon glow
    draw.ellipse([int(w*0.75), int(h*0.08), int(w*0.82), int(h*0.15)], fill=(220, 220, 230))
    draw.ellipse([int(w*0.76), int(h*0.09), int(w*0.81), int(h*0.14)], fill=(240, 240, 250))
    
    img = add_film_grain(img, 8)
    return img

def aether_pavilion(w=600, h=900):
    """Glass dome cultural center at night with interior glow."""
    img = Image.new('RGB', (w, h), (3, 3, 3))
    draw = ImageDraw.Draw(img)
    
    # Night sky with subtle city glow
    sky_stops = [
        (0.0, (5, 5, 8)),
        (0.4, (8, 8, 12)),
        (0.6, (10, 9, 12)),
        (0.75, (8, 7, 8)),
        (1.0, (3, 3, 3))
    ]
    make_gradient(draw, w, h, sky_stops)
    
    # Ground plane
    draw.rectangle([0, int(h*0.78), w, h], fill=(4, 4, 4))
    
    # Dome structure - outer arc
    cx, cy = w // 2, int(h * 0.58)
    radius = int(w * 0.30)
    
    # Draw dome with multiple arcs for depth
    for r in range(radius, radius - 25, -3):
        shade = int(15 + (radius - r) * 1.5)
        draw.arc([cx - r, cy - r, cx + r, cy + r], 180, 0, fill=(shade, shade, shade + 3), width=2)
    
    # Inner glow of the dome
    glow_radius = radius - 20
    for r in range(glow_radius, 0, -4):
        alpha = int(8 * (1 - r / glow_radius))
        draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(30, 25, 15, alpha))
    
    # Support beams
    for angle in [70, 90, 110]:
        rad = math.radians(angle)
        x1 = cx + int((radius + 10) * math.cos(rad))
        y1 = cy - int((radius + 10) * math.sin(rad))
        x2 = cx + int(w * 0.35 * math.cos(rad))
        y2 = h
        draw.line([(x1, y1), (x2, y2)], fill=(20, 20, 22), width=4)
        draw.line([(x1-1, y1), (x2-1, y2)], fill=(35, 35, 38), width=1)
    
    # Interior warm spots (people/events inside)
    random.seed(123)
    for _ in range(30):
        rx = random.randint(cx - radius + 20, cx + radius - 20)
        ry = random.randint(cy - radius + 30, cy + 20)
        # Check if inside dome
        if (rx - cx)**2 + (ry - cy)**2 < (radius - 25)**2:
            size = random.randint(2, 5)
            warmth = random.randint(140, 220)
            draw.ellipse([rx, ry, rx+size, ry+size], fill=(warmth, warmth - 20, warmth - 60))
    
    # Glass reflection streaks
    for _ in range(8):
        x = random.randint(cx - radius, cx + radius)
        y = cy - random.randint(10, radius)
        draw.line([(x, y), (x + random.randint(20, 60), y - random.randint(5, 15))], fill=(25, 25, 28), width=1)
    
    # Ambient ground lights
    for x in range(50, w - 50, 40):
        draw.ellipse([x, int(h*0.80), x+4, int(h*0.82)], fill=(60, 55, 35))
    
    img = add_film_grain(img, 5)
    return img

def yacht_club(w=600, h=900):
    """Private marina at night with yachts and infinity pool."""
    img = Image.new('RGB', (w, h), (2, 2, 4))
    draw = ImageDraw.Draw(img)
    
    # Deep night sky
    sky_stops = [
        (0.0, (2, 2, 6)),
        (0.35, (3, 3, 8)),
        (0.55, (4, 4, 6)),
        (1.0, (3, 3, 3))
    ]
    make_gradient(draw, w, h, sky_stops)
    
    # Water surface
    water_top = int(h * 0.58)
    for y in range(water_top, h):
        t = (y - water_top) / (h - water_top)
        r = int(3 + t * 4)
        g = int(3 + t * 5)
        b = int(4 + t * 6)
        draw.line([(0, y), (w, y)], fill=(r, g, b))
    
    # Water reflections (gold shimmer)
    random.seed(77)
    for _ in range(80):
        x = random.randint(0, w)
        y = random.randint(water_top, h)
        length = random.randint(15, 60)
        alpha = random.randint(8, 30)
        draw.rectangle([x, y, x + length, y + 1], fill=(alpha + 10, alpha + 5, alpha // 2))
    
    # Island silhouette
    island_points = [
        (0, water_top),
        (0, int(water_top - 15)),
        (int(w*0.15), int(water_top - 45)),
        (int(w*0.30), int(water_top - 35)),
        (int(w*0.45), int(water_top - 55)),
        (int(w*0.60), int(water_top - 40)),
        (int(w*0.75), int(water_top - 50)),
        (int(w*0.90), int(water_top - 30)),
        (w, int(water_top - 25)),
        (w, water_top),
        (0, water_top)
    ]
    draw.polygon(island_points, fill=(6, 6, 7))
    
    # Palm tree silhouettes
    for px in [int(w*0.20), int(w*0.35), int(w*0.70)]:
        draw.line([(px, water_top - 5), (px, water_top - 80)], fill=(5, 5, 6), width=3)
        for angle in [-30, -10, 10, 30, 50]:
            rad = math.radians(angle)
            x2 = px + int(50 * math.cos(rad))
            y2 = water_top - 80 + int(20 * math.sin(rad))
            draw.line([(px, water_top - 80), (x2, y2)], fill=(5, 5, 6), width=2)
    
    # Yacht silhouettes
    # Large yacht
    y1_x, y1_y = int(w*0.12), int(water_top + 8)
    draw.polygon([
        (y1_x, y1_y), (y1_x + 120, y1_y), 
        (y1_x + 110, y1_y - 25), (y1_x + 20, y1_y - 30),
        (y1_x, y1_y)
    ], fill=(8, 8, 9))
    # Mast
    draw.line([(y1_x + 55, y1_y - 28), (y1_x + 55, y1_y - 80)], fill=(10, 10, 11), width=2)
    
    # Second yacht
    y2_x, y2_y = int(w*0.55), int(water_top + 5)
    draw.polygon([
        (y2_x, y2_y), (y2_x + 100, y2_y),
        (y2_x + 95, y2_y - 22), (y2_x + 15, y2_y - 26),
        (y2_x, y2_y)
    ], fill=(8, 8, 9))
    draw.line([(y2_x + 50, y2_y - 24), (y2_x + 50, y2_y - 70)], fill=(10, 10, 11), width=2)
    
    # Cabin lights on yachts
    for yx, yy in [(y1_x + 30, y1_y - 18), (y1_x + 80, y1_y - 16), (y2_x + 25, y2_y - 15)]:
        draw.ellipse([yx, yy, yx+4, yy+4], fill=(220, 190, 120))
    
    # Stars
    for _ in range(50):
        sx, sy = random.randint(0, w), random.randint(0, int(h*0.40))
        draw.point((sx, sy), fill=(220, 220, 240))
    
    img = add_film_grain(img, 6)
    return img

def lumiere_residence(w=600, h=900):
    """Parisian boutique apartments with floor-to-ceiling windows at night."""
    img = Image.new('RGB', (w, h), (4, 4, 4))
    draw = ImageDraw.Draw(img)
    
    # Paris night sky (subtle city glow)
    sky_stops = [
        (0.0, (8, 8, 12)),
        (0.4, (12, 10, 12)),
        (0.6, (15, 12, 10)),
        (0.75, (10, 8, 8)),
        (1.0, (3, 3, 3))
    ]
    make_gradient(draw, w, h, sky_stops)
    
    # Building facade
    facade_x = int(w * 0.10)
    facade_w = int(w * 0.80)
    facade_top = int(h * 0.12)
    
    # Haussmann-style limestone facade
    draw.rectangle([facade_x, facade_top, facade_x + facade_w, h], fill=(18, 16, 14))
    
    # Floor divisions
    floors = 7
    floor_h = (h - facade_top) / floors
    for f in range(floors):
        fy = int(facade_top + f * floor_h)
        draw.line([(facade_x, fy), (facade_x + facade_w, fy)], fill=(28, 25, 22), width=2)
    
    # Vertical pilasters
    cols = 5
    col_w = facade_w / cols
    for c in range(cols + 1):
        cx = int(facade_x + c * col_w)
        draw.line([(cx, facade_top), (cx, h)], fill=(30, 27, 24), width=3)
    
    # Large windows with warm Parisian interior glow
    random.seed(88)
    for f in range(floors):
        for c in range(cols):
            if random.random() > 0.15:
                wx = int(facade_x + c * col_w + col_w * 0.15)
                wy = int(facade_top + f * floor_h + floor_h * 0.12)
                ww = int(col_w * 0.70)
                wh = int(floor_h * 0.60)
                
                # Window frame
                draw.rectangle([wx, wy, wx + ww, wy + wh], fill=(25, 22, 18))
                # Interior glow
                glow = random.randint(120, 220)
                draw.rectangle([wx + 3, wy + 3, wx + ww - 3, wy + wh - 3], 
                              fill=(glow, glow - 15, glow - 50))
                # Reflection highlight
                draw.rectangle([wx + 3, wy + 3, wx + ww - 3, wy + 8], fill=(240, 220, 160))
                # Chandelier hint
                if random.random() > 0.6:
                    cx_win = wx + ww // 2
                    cy_win = wy + wh // 2
                    draw.ellipse([cx_win - 3, cy_win - 3, cx_win + 3, cy_win + 3], fill=(255, 240, 200))
    
    # Balconies with iron railings
    for f in range(1, floors):
        for c in range(cols):
            bx = int(facade_x + c * col_w + col_w * 0.10)
            by = int(facade_top + f * floor_h - 5)
            bw = int(col_w * 0.80)
            draw.rectangle([bx, by, bx + bw, by + 4], fill=(40, 35, 30))
            # Railing details
            for rx in range(bx + 5, bx + bw - 5, 8):
                draw.line([(rx, by - 12), (rx, by)], fill=(35, 30, 26), width=1)
    
    # Ground floor - entrance with warm glow
    entrance_x = int(facade_x + facade_w * 0.35)
    entrance_w = int(facade_w * 0.30)
    draw.rectangle([entrance_x, int(h*0.88), entrance_x + entrance_w, h], fill=(60, 50, 35))
    # Door glow
    draw.rectangle([entrance_x + 10, int(h*0.90), entrance_x + entrance_w - 10, h], fill=(200, 175, 120))
    
    # Street lamp
    lamp_x = int(w * 0.05)
    draw.line([(lamp_x, h), (lamp_x, int(h*0.75))], fill=(30, 28, 25), width=3)
    draw.ellipse([lamp_x - 6, int(h*0.72), lamp_x + 6, int(h*0.78)], fill=(240, 220, 160))
    # Lamp glow on ground
    for r in range(40, 0, -5):
        a = int(20 * (1 - r/40))
        draw.ellipse([lamp_x - r, int(h*0.92) - r//3, lamp_x + r, int(h*0.92) + r//3], fill=(60, 55, 35, a))
    
    img = add_film_grain(img, 6)
    return img

def noir_tower(w=600, h=900):
    """Dark residential tower with vertical garden at night."""
    img = Image.new('RGB', (w, h), (3, 3, 3))
    draw = ImageDraw.Draw(img)
    
    # Urban night sky
    sky_stops = [
        (0.0, (5, 5, 8)),
        (0.3, (8, 7, 10)),
        (0.5, (10, 8, 8)),
        (0.7, (8, 6, 6)),
        (1.0, (3, 3, 3))
    ]
    make_gradient(draw, w, h, sky_stops)
    
    # Tower
    tower_x = int(w * 0.30)
    tower_w = int(w * 0.40)
    tower_top = int(h * 0.05)
    
    # Main tower body
    draw.rectangle([tower_x, tower_top, tower_x + tower_w, h], fill=(6, 6, 7))
    # Left edge highlight
    draw.line([(tower_x, tower_top), (tower_x, h)], fill=(18, 18, 20), width=2)
    # Right edge shadow
    draw.line([(tower_x + tower_w, tower_top), (tower_x + tower_w, h)], fill=(4, 4, 5), width=2)
    
    # Vertical garden strips (alternating dark green)
    random.seed(55)
    strips = 8
    strip_w = tower_w // (strips * 2)
    for i in range(strips):
        sx = tower_x + i * (tower_w // strips) + strip_w
        # Garden bed
        draw.rectangle([sx, tower_top + 20, sx + strip_w, h - 20], fill=(8, 12, 9))
        # Plants - random organic dots
        for _ in range(40):
            px = sx + random.randint(2, strip_w - 4)
            py = tower_top + 30 + random.randint(0, h - tower_top - 60)
            size = random.randint(1, 3)
            green = random.randint(20, 50)
            draw.ellipse([px, py, px+size, py+size], fill=(green//3, green, green//2))
        # Occasional flowering plant (warm accent)
        if random.random() > 0.5:
            fx = sx + random.randint(5, strip_w - 5)
            fy = tower_top + random.randint(50, h - 100)
            draw.ellipse([fx-2, fy-2, fx+2, fy+2], fill=(120, 80, 40))
    
    # Floor lines
    floors = 38
    floor_h = (h - tower_top) / floors
    for f in range(floors):
        fy = int(tower_top + f * floor_h)
        draw.line([(tower_x, fy), (tower_x + tower_w, fy)], fill=(10, 10, 11), width=1)
    
    # Windows
    for f in range(5, floors - 2):
        fy = int(tower_top + f * floor_h)
        # Random lit windows
        for wx in range(tower_x + 15, tower_x + tower_w - 15, 25):
            if random.random() > 0.45:
                draw.rectangle([wx, fy + 3, wx + 10, fy + 10], fill=(35, 30, 22))
                if random.random() > 0.6:
                    # Warm light
                    draw.rectangle([wx + 1, fy + 4, wx + 9, fy + 8], fill=(200, 170, 100))
    
    # Crown/top glow
    draw.ellipse([tower_x + tower_w//2 - 30, tower_top - 20, tower_x + tower_w//2 + 30, tower_top + 20], fill=(40, 35, 20, 50))
    draw.rectangle([tower_x + 10, tower_top, tower_x + tower_w - 10, tower_top + 5], fill=(200, 175, 100))
    
    # Neighboring buildings (silhouettes)
    draw.rectangle([0, int(h*0.25), int(w*0.20), h], fill=(5, 5, 6))
    draw.rectangle([int(w*0.75), int(h*0.30), w, h], fill=(5, 5, 6))
    
    # City lights in distance
    for _ in range(30):
        lx = random.choice([random.randint(5, int(w*0.18)), random.randint(int(w*0.78), w-5)])
        ly = random.randint(int(h*0.35), h)
        draw.point((lx, ly), fill=(60, 55, 40))
    
    img = add_film_grain(img, 7)
    return img


def main():
    os.makedirs('images', exist_ok=True)
    
    generators = [
        ('twin', twin_monolith),
        ('void', void_mansion),
        ('aether', aether_pavilion),
        ('yacht', yacht_club),
        ('lumiere', lumiere_residence),
        ('noir', noir_tower),
    ]
    
    for name, gen in generators:
        print(f"Generating {name}...")
        img = gen(600, 900)
        path = f'images/{name}.jpg'
        img.save(path, 'JPEG', quality=92, optimize=True)
        size = os.path.getsize(path)
        print(f"  Saved {path} ({size/1024:.1f} KB)")
    
    print("\nAll images generated successfully!")

if __name__ == '__main__':
    main()
