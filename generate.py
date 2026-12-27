"""Generates NexusHome's textures, models and Rust registration list. Run from home/."""
import json, random
from PIL import Image, ImageDraw

def texture(name, base, shade=10, draw=None):
    rng = random.Random(name)
    im = Image.new('RGBA', (16, 16))
    for y in range(16):
        for x in range(16):
            d = rng.randint(-shade, shade)
            im.putpixel((x, y), tuple(max(0, min(255, c + d)) for c in base) + (255,))
    if draw: draw(ImageDraw.Draw(im))
    im.save(f'assets/textures/{name}.png')

WOODS = {'oak': (166, 124, 72), 'spruce': (112, 82, 50), 'dark_oak': (70, 47, 26)}
for wood, c in WOODS.items():
    dark = tuple(v - 40 for v in c)
    texture(f'{wood}_planks', c, 7, lambda d: [d.line([(0, y), (15, y)], fill=dark) for y in (3, 7, 11, 15)])
texture('metal', (58, 60, 68), 6)
texture('glow', (255, 204, 96), 14)
texture('shade', (232, 214, 170), 6)
texture('clay', (170, 92, 62), 8)
texture('soil', (74, 50, 34), 14)
texture('leaf', (62, 138, 62), 30)
texture('rug', (124, 108, 242), 6, lambda d: (d.rectangle([1, 1, 14, 14], outline=(61, 220, 151)),
                                             d.rectangle([5, 5, 10, 10], outline=(255, 255, 255))))

def books(d):
    rng = random.Random(7)
    for top in (1, 9):
        x = 0
        while x < 16:
            w = rng.choice([2, 2, 3])
            colour = rng.choice([(150, 50, 50), (50, 90, 150), (60, 130, 80), (180, 150, 70)])
            d.rectangle([x, top + rng.randint(0, 2), x + w - 1, top + 5], fill=colour)
            x += w
texture('books', (40, 28, 18), 3, books)

def face(d):
    d.ellipse([1, 1, 14, 14], fill=(240, 236, 224), outline=(40, 40, 40))
    for p in [(7, 2), (13, 7), (7, 13), (2, 7)]: d.point(p, fill=(40, 40, 40))
    d.line([(7, 7), (7, 3)], fill=(20, 20, 20)); d.line([(7, 7), (11, 8)], fill=(20, 20, 20))
texture('clock_face', (112, 82, 50), 3, face)

def painting(d):
    d.rectangle([0, 0, 15, 15], fill=(130, 190, 240))
    d.ellipse([10, 2, 13, 5], fill=(255, 220, 90))
    d.polygon([(0, 15), (5, 6), (11, 15)], fill=(84, 112, 96))
    d.polygon([(5, 15), (11, 8), (15, 13), (15, 15)], fill=(62, 138, 62))
texture('painting', (0, 0, 0), 0, painting)

# Models face north: the back of a chair or wall piece is at high z.
def box(x1, y1, z1, x2, y2, z2, tex='w', north=None):
    faces = {f: {'texture': f'#{tex}', 'uv': [0, 0, 16, 16]} for f in ('north', 'south', 'east', 'west', 'up', 'down')}
    if north: faces['north'] = {'texture': f'#{north}', 'uv': [0, 0, 16, 16]}
    return {'from': [x1, y1, z1], 'to': [x2, y2, z2], 'faces': faces}

def legs(inset, height, size=2):
    spots = (inset, 16 - inset - size)
    return [box(x, 0, z, x + size, height, z + size) for x in spots for z in spots]

WOODEN = {
    'stool': ('Stool', 'seat: Some(9)', legs(3, 7) + [box(2, 7, 2, 14, 9, 14)]),
    'chair': ('Chair', 'seat: Some(9)', legs(2, 7) + [box(2, 7, 2, 14, 9, 14), box(2, 9, 12, 14, 16, 14)]),
    'bench': ('Bench', 'seat: Some(9)', [box(0, 7, 3, 16, 9, 13), box(1, 0, 4, 3, 7, 12),
              box(13, 0, 4, 15, 7, 12), box(0, 11, 12, 16, 15, 14), box(1, 9, 12, 3, 11, 14), box(13, 9, 12, 15, 11, 14)]),
    'small_table': ('Small Table', '', [box(2, 12, 2, 14, 14, 14), box(7, 1, 7, 9, 12, 9), box(4, 0, 4, 12, 1, 12)]),
    'dining_table': ('Dining Table', '', legs(1, 13) + [box(0, 13, 0, 16, 15, 16)]),
    'bookshelf': ('Bookshelf', '', [box(0, 0, 0, 16, 1, 16), box(0, 15, 0, 16, 16, 16), box(0, 1, 0, 1, 15, 16),
                  box(15, 1, 0, 16, 15, 16), box(1, 1, 1, 15, 15, 16, north='b')]),
    'picture_frame': ('Picture Frame', 'wall: true', [box(2, 3, 15, 14, 13, 16, north='p')]),
    'clock': ('Clock', 'wall: true', [box(3, 3, 14, 13, 13, 16, north='c')]),
}
OTHER = {
    'lantern': ('Lantern', 'light: true', [box(5, 0, 5, 11, 1, 11, 'm'), box(5, 1, 5, 11, 7, 11, 'g'),
                box(4, 7, 4, 12, 8, 12, 'm'), box(7, 8, 7, 9, 10, 9, 'm')]),
    'floor_lamp': ('Floor Lamp', 'light: true', [box(4, 0, 4, 12, 1, 12, 'm'), box(7, 1, 7, 9, 11, 9, 'm'),
                   box(3, 11, 3, 13, 16, 13, 's')]),
    'potted_plant': ('Potted Plant', '', [box(5, 0, 5, 11, 5, 11, 't'), box(6, 5, 6, 10, 5.5, 10, 'd'),
                     box(7, 5, 7, 9, 10, 9, 'l'), box(4, 8, 4, 12, 14, 12, 'l')]),
    'rug': ('Rug', 'carpet: Some("minecraft:white_carpet".into())', [box(0, 0, 0, 16, 1.25, 16, 'r')]),
}
TEX = {'m': 'metal', 'g': 'glow', 's': 'shade', 't': 'clay', 'd': 'soil', 'l': 'leaf', 'r': 'rug',
       'b': 'books', 'c': 'clock_face', 'p': 'painting'}
DISPLAY = {'gui': {'rotation': [30, 225, 0], 'scale': [0.625] * 3},
           'ground': {'translation': [0, 3, 0], 'scale': [0.25] * 3},
           'thirdperson_righthand': {'rotation': [75, 45, 0], 'translation': [0, 2.5, 0], 'scale': [0.375] * 3},
           'firstperson_righthand': {'rotation': [0, 45, 0], 'scale': [0.4] * 3}}

items = []
def emit(name, title, options, elements, wood):
    used = {f['texture'][1:] for e in elements for f in e['faces'].values()}
    textures = {k: f"home:block/{f'{wood}_planks' if k == 'w' else TEX[k]}" for k in sorted(used)}
    textures['particle'] = next(iter(textures.values()))
    json.dump({'textures': textures, 'elements': elements, 'display': DISPLAY},
              open(f'assets/models/{name}.json', 'w'), separators=(',', ':'))
    items.append((name, title, options))

for wood in WOODS:
    for key, (title, options, elements) in WOODEN.items():
        emit(f'{wood}_{key}', f"{wood.replace('_', ' ').title()} {title}", options, elements, wood)
for key, (title, options, elements) in OTHER.items():
    emit(key, title, options, elements, 'oak')

names = sorted([f'{w}_planks' for w in WOODS] + ['metal', 'glow', 'shade', 'clay', 'soil', 'leaf', 'rug',
                                                 'books', 'clock_face', 'painting'])
out = ['// Generated by generate.py. Do not edit.', 'use nexusbridge_sdk::{Furniture, Model, Pack};', '',
       'pub fn content() -> Pack {', '    Pack::new("home")']
out += [f'        .texture("block/{n}", include_bytes!("../assets/textures/{n}.png"))' for n in names]
for name, title, options in items:
    opts = f'Furniture {{ {options}, ..Furniture::default() }}' if options else 'Furniture::default()'
    out.append(f'        .furniture_with("{name}", "{title}", Model::Json(include_str!("../assets/models/{name}.json").into()), {opts})')
out.append('}')
open('src/content.rs', 'w').write('\n'.join(out) + '\n')
print(len(items), 'items')
