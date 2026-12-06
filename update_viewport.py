import glob
import os

for f in glob.glob('*.html'):
    with open(f, 'r', encoding='utf-8') as file:
        content = file.read()
    
    # Replace the viewport tag
    content = content.replace('<meta name="viewport" content="width=device-width, initial-scale=1.0">', '<meta name="viewport" content="width=1400">')
    
    with open(f, 'w', encoding='utf-8') as file:
        file.write(content)

print("Viewport updated successfully in all HTML files.")
