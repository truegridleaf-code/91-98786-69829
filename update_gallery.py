import os
import re

dir_path = r'c:\Users\SHIVAM KR\OneDrive\Documents\OneDrive\Documents\Desktop\Suraj Kumar\Chrome\Demo\3'
html_path = os.path.join(dir_path, 'index.html')
tmp_path = os.path.join(dir_path, 'index_tmp.html')

with open(html_path, 'r', encoding='utf-8') as f:
    content = f.read()

images = [f for f in os.listdir(dir_path) if f.startswith('imgi_') and f.endswith('.jpg')]

categories = ['roof', 'wall', 'basement', 'bathroom']
locations = ['Zirakpur, Punjab', 'Dera Bassi, Punjab', 'Chandigarh', 'Mohali, Punjab', 'Panchkula', 'Bhankharpur, Punjab']

gallery_items = []
for i, img in enumerate(images):
    cat = categories[i % len(categories)]
    loc = locations[i % len(locations)]
    item = f"    {{ id: {i+1}, type: 'photo', category: '{cat}', title: 'Waterproofing Project {i+1}', location: '{loc}', src: '{img}', thumb: '{img}' }},"
    gallery_items.append(item)

gallery_str = "const galleryData = [\n" + "\n".join(gallery_items) + "\n  ];"

new_content = re.sub(r'const galleryData = \[.*?\];', gallery_str, content, flags=re.DOTALL)

with open(tmp_path, 'w', encoding='utf-8') as f:
    f.write(new_content)

os.replace(tmp_path, html_path)
print(f"Updated index.html with {len(images)} images.")
