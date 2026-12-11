import json, random
random.seed(8)
# category -> (name, emoji, min price, max price, colour1, colour2, description)
C = {
"Electronics":[("Laptop","💻",15000,60000,"#4f46e5","#06b6d4","Runs fast, charger included."),("Smartphone","📱",5000,35000,"#0ea5e9","#8b5cf6","Dual SIM, clean screen."),("Bluetooth Speaker","🔊",1200,6000,"#7c3aed","#22d3ee","Loud clear sound, long battery."),("Earphones","🎧",500,4500,"#2563eb","#a78bfa","Comfortable, good bass."),("Power Bank","🔋",800,3000,"#0891b2","#4ade80","Fast charging, 10000mAh."),("Tablet","📲",6000,25000,"#6366f1","#f472b6","Great for notes and reading."),("Scientific Calculator","🧮",800,2500,"#0f766e","#38bdf8","Allowed in exams."),("Wireless Mouse","🖱️",400,1800,"#4338ca","#67e8f9","Smooth, USB receiver included."),("Flash Disk","💾",400,2000,"#1d4ed8","#34d399","Fast transfer speeds."),("Smart Watch","⌚",2000,9000,"#7e22ce","#f0abfc","Tracks steps and sleep.")],
"Books":[("Textbook","📘",300,3500,"#f59e0b","#ef4444","Few highlights, no torn pages."),("Revision Notes","📝",150,800,"#10b981","#84cc16","Neat and complete."),("Past Papers Bundle","📄",100,600,"#14b8a6","#fde047","Last 5 years with answers."),("Novel","📖",200,900,"#e11d48","#fb923c","Great read, good condition."),("Dictionary","📚",300,1200,"#d97706","#fcd34d","Oxford, hardcover."),("Lab Manual","🔬",200,700,"#059669","#a3e635","Complete with all experiments."),("Reference Book","📕",500,3000,"#be123c","#f97316","Hardcover, latest edition."),("Programming Guide","💡",400,2500,"#ca8a04","#f87171","Covers basics to advanced.")],
"Furniture":[("Mattress","🛏️",2500,9000,"#ec4899","#f97316","Clean and firm."),("Study Table","🪑",2000,6500,"#b45309","#fbbf24","Sturdy wooden table."),("Plastic Chair","💺",300,1200,"#db2777","#fb923c","Strong, easy to carry."),("Bookshelf","🗄️",1500,5500,"#92400e","#fcd34d","4 shelves, fits a hostel room."),("Wardrobe","🚪",2500,8000,"#9d174d","#fda4af","Zip-up cloth wardrobe."),("Bed Frame","🛌",3500,12000,"#c2410c","#fdba74","Metal frame, easy to assemble."),("Reading Lamp","💡",400,1800,"#d97706","#fde68a","Bright LED, adjustable.")],
"Clothing":[("Jacket","🧥",800,3500,"#1d4ed8","#38bdf8","Warm and stylish."),("Sneakers","👟",1200,5000,"#db2777","#fda4af","Comfortable for daily wear."),("Jeans","👖",500,2000,"#1e40af","#60a5fa","Good fit, no tears."),("Hoodie","🧶",600,2500,"#7c3aed","#c4b5fd","Soft and warm."),("Official Shoes","👞",1000,3500,"#78350f","#d6a461","Polished, good for presentations."),("Dress","👗",600,3000,"#c026d3","#f9a8d4","Worn once."),("Backpack","🎒",700,3000,"#0d9488","#5eead4","Strong zips, many pockets."),("Suit Jacket","🤵",1500,5000,"#1e293b","#64748b","Perfect for interviews."),("Lab Coat","🥼",400,1200,"#0e7490","#cffafe","Clean white coat.")],
"Home":[("Electric Kettle","☕",700,2000,"#dc2626","#fb923c","Boils fast, works perfectly."),("Two-Plate Cooker","🍳",1800,4500,"#475569","#f43f5e","Both plates work."),("Cooking Set","🥘",900,3500,"#ea580c","#fde047","Sufuria set with lids."),("Microwave","📻",4000,10000,"#334155","#fb7185","Works well, 20L."),("Bucket & Basin Set","🪣",300,900,"#0284c7","#67e8f9","Strong plastic."),("Iron Box","🧺",600,1800,"#b91c1c","#fca5a5","Heats evenly."),("Water Dispenser","🚰",2500,7000,"#0369a1","#7dd3fc","Hot and cold taps."),("Curtains","🪟",400,1500,"#a21caf","#f0abfc","Fits a standard window."),("Fan","🌀",1200,3500,"#0f766e","#99f6e4","Quiet and powerful.")],
"Sports":[("Football","⚽",500,1800,"#0f766e","#a3e635","Match quality."),("Mountain Bicycle","🚲",5000,15000,"#16a34a","#22d3ee","Smooth gears, strong brakes."),("Gym Dumbbells","🏋️",800,3500,"#b91c1c","#fdba74","Pair, cast iron."),("Tennis Racket","🎾",1000,4000,"#65a30d","#fde047","Light and balanced."),("Basketball","🏀",600,2000,"#ea580c","#fdba74","Good grip."),("Skipping Rope","🤸",150,600,"#e11d48","#fda4af","Adjustable length."),("Yoga Mat","🧘",500,1800,"#7c3aed","#5eead4","Non-slip, thick."),("Running Shoes","🏃",1500,5500,"#2563eb","#4ade80","Light and comfortable.")],
"Other":[("Guitar","🎸",3500,12000,"#7c3aed","#f472b6","Acoustic, sounds great."),("Umbrella","☂️",200,700,"#0891b2","#a5b4fc","Strong and windproof."),("Padlock Set","🔒",200,800,"#475569","#fcd34d","Two locks with keys."),("Art Set","🎨",500,2500,"#db2777","#fde047","Brushes, paints and canvas."),("Calculator Case","🎁",150,500,"#6d28d9","#f9a8d4","Hard protective case."),("Hostel Starter Pack","📦",1500,5000,"#ea580c","#a3e635","Bucket, hangers, basin, cups."),("Camera","📷",5000,25000,"#1e293b","#f43f5e","Takes sharp photos."),("Keyboard (Piano)","🎹",4000,15000,"#334155","#a78bfa","61 keys, power adapter included.")]
}
ADJ = ["","","","Neat ","Clean ","Almost new ","Strong ","Original ","Quality ","Affordable "]
NOTE = ["", " Price slightly negotiable.", " Pick up from main gate.", " Selling because I am graduating.", " Hostel delivery possible.", " Serious buyers only.", " Used for one semester."]
COND = ["New","Used - Good","Used - Good","Used - Fair"]
NAMES = ["Brian","Faith","Kevin","Mary","Peter","Grace","Alex","Linda","Samuel","Dorcas","Victor","Ian","Esther","Dennis","Joyce","Collins","Winnie","Felix","Mercy","Eric","Naomi","Oscar","Beatrice","Kennedy","Lilian","Moses","Ruth","Patrick","Janet","Isaac"]
INIT = "ABCDEFGHJKMNOPRSTW"
cats = list(C)
items = []; seen = set(); i = 0
while len(items) < 300:
    cat = cats[i % len(cats)]; i += 1
    name, emo, lo, hi, c1, c2, desc = random.choice(C[cat])
    title = random.choice(ADJ) + name
    if title in seen:
        title += " (%s)" % random.choice(["Set A","Set B","Large","Small","Black","Blue","Red","Grey","Pro","Basic","2nd Year","Lite"])
    if title in seen: continue
    seen.add(title)
    price = round(random.randint(lo, hi) / 50) * 50 or lo
    items.append({"id": len(items) + 1, "title": title, "category": cat, "price": price,
      "condition": random.choice(COND), "seller": "%s %s." % (random.choice(NAMES), random.choice(INIT)),
      "phone": "07%s" % random.randint(10000000, 99999999), "desc": desc + random.choice(NOTE),
      "emoji": emo, "c1": c1, "c2": c2})
json.dump(items, open("data/items.json", "w"), ensure_ascii=False, indent=0)
print(len(items), "items written to data/items.json")
