import re
import os

with open('index.html', 'r', encoding='utf-8') as f:
    content = f.read()

# Replace Phone Numbers
content = content.replace('09896388003', '09878669829')
content = content.replace('919896388003', '919878669829')

# Replace Email
content = content.replace('info@sikkawaterproofing.com', 'info@dropfixitwaterproofing.com')

# Replace Name instances
content = content.replace('Sikka Waterproofing', 'Drop Fixit Waterproofing')
content = content.replace('Sikka', 'Drop Fixit')

# Replace Address
content = content.replace(
    'Shop no-56, Kabir Panthi Mohalla, Pinjore,<br />Panchkula, Haryana 134102',
    'Shop No.1, VPO Bhankharpur,<br />near Zirakpur, Dera Bassi, Punjab 140201'
)
content = content.replace(
    'Shop no-56, Kabir Panthi Mohalla, Pinjore, Panchkula, Haryana 134102',
    'Shop No.1, VPO Bhankharpur, near Zirakpur, Dera Bassi, Punjab 140201'
)

# Replace Hours
content = content.replace('Mon–Sun: 9:00 AM – 8:00 PM', 'Open 24 hours')
content = content.replace(
    '<span>Tuesday – Monday</span><span class="text-green-400 font-medium">9:00 AM – 8:00 PM</span>',
    '<span>Mon – Sun</span><span class="text-green-400 font-medium">Open 24 hours</span>'
)

# Replace Google Maps Link
content = content.replace('https://maps.app.goo.gl/9RLqvPxfreM2mw119', 'https://maps.app.goo.gl/ZVuL7nAPqfJdk6cV6')

# Replace Embed Map URL
content = content.replace(
    'q=Sikka+Waterproofing+Pinjore+Haryana',
    'q=Drop+Fixit+Waterproofing+Bhankharpur+Punjab'
)
content = content.replace(
    'q=Drop+Fixit+Waterproofing+Pinjore+Haryana',
    'q=Drop+Fixit+Waterproofing+Bhankharpur+Punjab'
)

with open('index_new.html', 'w', encoding='utf-8') as f:
    f.write(content)

os.replace('index_new.html', 'index.html')
print("Done updating index.html")
