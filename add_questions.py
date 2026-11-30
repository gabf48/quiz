import json

with open('questions.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

# Add more questions
new_questions = [
    # More math - tricky operations
    {'question': 'Cât face 35 : 5 + 4 × 3?', 'options': ['19', '17', '23', '15'], 'answer': '19', 'category': 'math'},
    {'question': 'Cât face 16 × 2 - 24 : 4?', 'options': ['26', '28', '30', '24'], 'answer': '26', 'category': 'math'},
    {'question': 'Cât face 45 - 9 × 4?', 'options': ['9', '144', '36', '27'], 'answer': '9', 'category': 'math'},
    {'question': 'Cât face 27 : 3 + 5 × 4?', 'options': ['29', '27', '31', '23'], 'answer': '29', 'category': 'math'},
    {'question': 'Cât face 11 × 7 - 50 : 5?', 'options': ['67', '57', '77', '47'], 'answer': '67', 'category': 'math'},
    {'question': 'Cât face 64 : 8 × 2?', 'options': ['16', '4', '32', '8'], 'answer': '16', 'category': 'math'},
    {'question': 'Cât face 19 + 23 - 15?', 'options': ['27', '25', '31', '33'], 'answer': '27', 'category': 'math'},
    {'question': 'Cât face 100 : 4 - 18 : 3?', 'options': ['19', '22', '16', '25'], 'answer': '19', 'category': 'math'},
    {'question': 'Cât face 12 × 3 + 16 : 4?', 'options': ['40', '36', '44', '32'], 'answer': '40', 'category': 'math'},
    {'question': 'Cât face 81 : 9 + 7 × 3?', 'options': ['30', '24', '27', '33'], 'answer': '30', 'category': 'math'},
    {'question': 'Cât face 14 × 5 - 30 : 2?', 'options': ['55', '65', '45', '70'], 'answer': '55', 'category': 'math'},
    {'question': 'Cât face 20 : 2 + 9 × 2?', 'options': ['28', '22', '38', '18'], 'answer': '28', 'category': 'math'},

    # More European capitals
    {'question': 'Care este capitala Lituaniei?', 'options': ['Kaunas', 'Vilnius', 'Klaipeda', 'Siauliai'], 'answer': 'Vilnius', 'category': 'geography'},
    {'question': 'Care este capitala Letoniei?', 'options': ['Daugavpils', 'Riga', 'Liepaja', 'Jelgava'], 'answer': 'Riga', 'category': 'geography'},
    {'question': 'Care este capitala Estoniei?', 'options': ['Tartu', 'Tallinn', 'Narva', 'Parnu'], 'answer': 'Tallinn', 'category': 'geography'},
    {'question': 'Care este capitala Cehiei?', 'options': ['Brno', 'Praha', 'Ostrava', 'Plzen'], 'answer': 'Praha', 'category': 'geography'},
    {'question': 'Care este capitala Slovaciei?', 'options': ['Kosice', 'Bratislava', 'Presov', 'Zilina'], 'answer': 'Bratislava', 'category': 'geography'},
    {'question': 'Care este capitala Sloveniei?', 'options': ['Maribor', 'Ljubljana', 'Celje', 'Kranj'], 'answer': 'Ljubljana', 'category': 'geography'},
    {'question': 'Care este capitala Croatiei?', 'options': ['Split', 'Zagreb', 'Rijeka', 'Osijek'], 'answer': 'Zagreb', 'category': 'geography'},
    {'question': 'Care este capitala Serbiei?', 'options': ['Novi Sad', 'Belgrad', 'Nis', 'Kragujevac'], 'answer': 'Belgrad', 'category': 'geography'},
    {'question': 'Care este capitala Bulgariei?', 'options': ['Plovdiv', 'Sofia', 'Varna', 'Burgas'], 'answer': 'Sofia', 'category': 'geography'},
    {'question': 'Care este capitala Ungariei?', 'options': ['Debrecen', 'Budapesta', 'Szeged', 'Miskolc'], 'answer': 'Budapesta', 'category': 'geography'},
    {'question': 'Care este capitala Republicii Moldova?', 'options': ['Balti', 'Chisinau', 'Tiraspol', 'Bender'], 'answer': 'Chisinau', 'category': 'geography'},
    {'question': 'Care este capitala Greciei?', 'options': ['Thessaloniki', 'Atena', 'Patras', 'Heraklion'], 'answer': 'Atena', 'category': 'geography'},
    {'question': 'Care este capitala Ciprului?', 'options': ['Limassol', 'Nicosia', 'Larnaca', 'Paphos'], 'answer': 'Nicosia', 'category': 'geography'},
    {'question': 'Care este capitala Maltei?', 'options': ['Mdina', 'Valletta', 'Sliema', 'Birgu'], 'answer': 'Valletta', 'category': 'geography'},
    {'question': 'Care este capitala Islandei?', 'options': ['Akureyri', 'Reykjavik', 'Kopavogur', 'Hafnarfjordur'], 'answer': 'Reykjavik', 'category': 'geography'},
    {'question': 'Care este capitala Liechtenstein-ului?', 'options': ['Schaan', 'Vaduz', 'Balzers', 'Triesen'], 'answer': 'Vaduz', 'category': 'geography'},
    {'question': 'Care este capitala Monaco?', 'options': ['Monte Carlo', 'Monaco-Ville', 'La Condamine', 'Fontvieille'], 'answer': 'Monaco-Ville', 'category': 'geography'},
    {'question': 'Care este capitala San Marino?', 'options': ['Borgo Maggiore', 'San Marino', 'Serravalle', 'Domagnano'], 'answer': 'San Marino', 'category': 'geography'},
    {'question': 'Care este capitala Vaticanului?', 'options': ['Roma', 'Citta del Vaticano', 'Castel Gandolfo', 'Laterano'], 'answer': 'Citta del Vaticano', 'category': 'geography'},

    # More history
    {'question': 'In ce an a inceput Revolutia Industriala (aprox.)?', 'options': ['1760', '1800', '1850', '1900'], 'answer': '1760', 'category': 'history'},
    {'question': 'Cine a fost ultimul imparatul Romaniei?', 'options': ['Mihai I', 'Carol II', 'Ferdinand I', 'Carol I'], 'answer': 'Mihai I', 'category': 'history'},
    {'question': 'In ce an a intrat Romania in Primul Razboi Mondial?', 'options': ['1914', '1916', '1917', '1918'], 'answer': '1916', 'category': 'history'},
    {'question': 'Cine a semnat Tratatul de la Versailles pentru Romania?', 'options': ['Ion I.C. Bratiani', 'Take Ionescu', 'Alexandru Vaida-Voevod', 'Nicolae Titulescu'], 'answer': 'Ion I.C. Bratiani', 'category': 'history'},
    {'question': 'In ce an a cazut Constantinopolul?', 'options': ['1453', '1450', '1455', '1460'], 'answer': '1453', 'category': 'history'},
    {'question': 'Cine a fost primul astronaut american in spatiu?', 'options': ['John Glenn', 'Alan Shepard', 'Neil Armstrong', 'Gus Grissom'], 'answer': 'Alan Shepard', 'category': 'history'},
    {'question': 'In ce an a avut loc Marea Depresiune?', 'options': ['1929', '1933', '1925', '1935'], 'answer': '1929', 'category': 'history'},

    # More science
    {'question': 'Care este cel mai usor gaz nobil?', 'options': ['Hidrogen', 'Heliu', 'Neon', 'Argon'], 'answer': 'Heliu', 'category': 'science'},
    {'question': 'Cate cromozomi are celula umana?', 'options': ['44', '46', '48', '50'], 'answer': '46', 'category': 'science'},
    {'question': 'Care este viteza luminii (aprox. km/s)?', 'options': ['300.000', '150.000', '450.000', '600.000'], 'answer': '300.000', 'category': 'science'},
    {'question': 'Care este simbolul chimic al aurului?', 'options': ['Ag', 'Au', 'Ar', 'Pt'], 'answer': 'Au', 'category': 'science'},
    {'question': 'Care este cel mai mare organ al omului?', 'options': ['Ficat', 'Pielea', 'Creierul', 'Inima'], 'answer': 'Pielea', 'category': 'science'},
    {'question': 'Ce planeta este cunoscuta ca "Planeta Rosie"?', 'options': ['Venus', 'Mars', 'Jupiter', 'Saturn'], 'answer': 'Mars', 'category': 'science'},

    # More general knowledge
    {'question': 'Cate note muzicale sunt intr-o gama majora?', 'options': ['5', '7', '8', '12'], 'answer': '7', 'category': 'general'},
    {'question': 'Care este moneda Elvetiei?', 'options': ['Euro', 'Franc elvetian', 'Dolar', 'Lira'], 'answer': 'Franc elvetian', 'category': 'general'},
    {'question': 'Cat face 3 la puterea 5?', 'options': ['243', '125', '729', '216'], 'answer': '243', 'category': 'general'},
    {'question': 'Care este cel mai mare lac din lume?', 'options': ['Lacul Superior', 'Lacul Victoria', 'Marea Caspii', 'Lacul Baikal'], 'answer': 'Marea Caspii', 'category': 'general'},
    {'question': 'In ce limba a fost scris originalul "Don Quijote"?', 'options': ['Franceza', 'Italiana', 'Spaniola', 'Portugheza'], 'answer': 'Spaniola', 'category': 'general'},
    {'question': 'Cate state are SUA?', 'options': ['48', '50', '52', '46'], 'answer': '50', 'category': 'general'},
]

data.extend(new_questions)

with open('questions.json', 'w', encoding='utf-8') as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

print(f'Added {len(new_questions)} questions')
cats = {}
for q in data:
    cat = q.get('category', 'unknown')
    cats[cat] = cats.get(cat, 0) + 1
print('New distribution:')
for cat, count in sorted(cats.items()):
    print(f'  {cat}: {count}')
print(f'Total: {len(data)}')