"""Aquaphor Cyprus content, 8 Dec 2026 onward. Checked against PRODUCTS.md."""
C = "📞 80010220 · WhatsApp +357 97 903057"
BASE = "#AquaphorCyprus #φίλτρανερού #καθαρόνερό #Κύπρος #Cyprus #waterfilter"

def cap(gr, en, tags=""):
    return f"{gr.strip()}\n{C}\n\n—\n\n{en.strip()}\n{C}\n\n{BASE} {tags}".strip()

def cta(gr="Μιλήστε μας σήμερα", en="Talk to us today", body=None):
    d = {"kicker": "Επικοινωνία · Contact", "gr": gr, "en": en, "contact": True, "size": 80}
    if body: d["body"] = body
    return d

BOTH = ("Ερχόμαστε εμείς ή το παραγγέλνετε online.", "We come to you, or you order it online.")

W1 = [
 {"id": "1208", "date": "Tue 8 Dec", "gr_date": "Τρίτη 8/12", "time": "18:30", "kind": "reel", "title": "VIDEO · Τι κράτησε το φίλτρο",
  "reel": "r_1208.mp4",
  "story": {"kicker": "Ερώτηση · Question", "gr": "Πότε αλλάξατε<br>τελευταία φορά<br>το φίλτρο σας;", "en": "When did you last change your filter?", "cta": "Ρωτήστε μας · 80010220",
            "photo": "pro_dwm101s.jpg", "pos": "62% 50%"},
  "caption": cap("""👀 Αυτό κράτησε το φίλτρο της κεντρικής παροχής πριν φτάσει το νερό στις βρύσες σας.

Άμμος, σκουριά και σωματίδια μένουν στο φίλτρο, όχι στις βρύσες και στις συσκευές σας. Δίπλα του, ένα καινούργιο ανταλλακτικό φίλτρο.

Ώρα για αλλαγή; Ερχόμαστε εμείς ή το παραγγέλνετε online.""",
  """👀 This is what the main-supply filter held back before the water reached your taps.

Sand, rust and particles stay in the filter, not in your taps and appliances. Next to it, a new replacement filter.

Time for a change? We come to you, or you order it online.""", "#ανταλλακτικόφίλτρο #σπίτι")},

 {"id": "1209", "date": "Wed 9 Dec", "gr_date": "Τετάρτη 9/12", "time": "18:30", "kind": "carousel", "title": "Ανταλλακτικά φίλτρα, όπως σας βολεύει",
  "post": {"kicker": "Ανταλλακτικά · Replacements", "gr": "Ανταλλακτικά φίλτρα,<br>όπως σας βολεύει", "en": "Replacement filters, your way", "size": 80,
           "chips": [("Ερχόμαστε εμείς", "We come to you"), ("Ή online", "Or order online"), ("Σας θυμίζουμε", "We remind you")],
           "photo": "pro_dwm101s.jpg", "pos": "50% 62%", "hp": 760},
  "slides": [
    {"cover": True, "kicker": "Ανταλλακτικά · Replacements", "gr": "Ανταλλακτικά φίλτρα,<br>όπως σας βολεύει", "en": "Replacement filters, your way", "size": 80,
     "cta": "Σύρετε · Swipe →", "photo": "pro_dwm101s.jpg", "pos": "50% 62%", "hp": 760},
    {"num": "01", "kicker": "Επιλογή 1 · Option 1", "gr": "Ερχόμαστε εμείς", "en": "We come and change them",
     "body": ("Κλείνετε ραντεβού και τα αλλάζουμε στον χώρο σας.", "Book a visit and we change them at your place.")},
    {"num": "02", "kicker": "Επιλογή 2 · Option 2", "gr": "Ή τα παραγγέλνετε online", "en": "Or you order them online",
     "body": ("Όποτε σας βολεύει, και τα αλλάζετε μόνοι σας.", "Whenever it suits you, and you change them yourself.")},
    {"num": "03", "kicker": "Και · Plus", "gr": "Σας θυμίζουμε πότε", "en": "We remind you when it's time",
     "body": ("Δεν χρειάζεται να το θυμάστε εσείς.", "You don't have to keep track.")},
    cta("Χρειάζεστε ανταλλακτικό φίλτρο;", "Need a replacement filter?")],
  "story": {"kicker": "Ανταλλακτικά · Replacements", "gr": "Εμείς ή<br>online;", "en": "We change it, or you order it online", "cta": "WhatsApp · 97 903057",
            "photo": "katalog_Morion_101s_final_4k_s.jpg", "pos": "50% 60%"},
  "caption": cap("""🔄 Ανταλλακτικά φίλτρα, όπως σας βολεύει:

✅ Ερχόμαστε εμείς και τα αλλάζουμε
✅ Ή τα παραγγέλνετε online
✅ Και σας θυμίζουμε πότε είναι η ώρα""",
  """🔄 Replacement filters, the way that suits you:

✅ We come and change them for you
✅ Or you order them online
✅ And we remind you when it's time""", "#ανταλλακτικόφίλτρο")},

 {"id": "1210", "date": "Thu 10 Dec", "gr_date": "Πέμπτη 10/12", "time": "18:30", "kind": "reel", "title": "VIDEO · Τι κρύβει αυτό το ντουλάπι;",
  "reel": "r_1210.mp4",
  "story": {"kicker": "Ερώτηση · Question", "gr": "Ποιο φίλτρο<br>σας ταιριάζει;", "en": "Not sure which filter fits your home?", "cta": "Ρωτήστε μας · 80010220",
            "photo": "aq_kitchen_ro.jpg", "pos": "60% 50%"},
  "caption": cap("""🚪 Τι κρύβει αυτό το ντουλάπι;

Έναν αποσκληρυντή και ένα προφίλτρο στην κεντρική παροχή. Μαζί προστατεύουν όλο το σπίτι: λιγότερα άλατα σε βρύσες, ντους, θερμοσίφωνα και πλυντήρια.

Το εγκαθιστούμε εμείς, τακτοποιημένα και χωρίς να φαίνεται.""",
  """🚪 What's inside this cabinet?

A water softener and a pre-filter on the main supply. Together they protect the whole house: less limescale in taps, shower, water heater and washing machines.

We install it for you, neat and out of sight.""", "#αποσκληρυντής #σκληρόνερό #άλατα")},

 {"id": "1211", "date": "Fri 11 Dec", "gr_date": "Παρασκευή 11/12", "time": "18:30", "kind": "post", "title": "Φιλτράρισμα για όλο το σπίτι",
  "post": {"kicker": "Όλο το σπίτι · Whole house", "gr": "Φιλτράρισμα<br>για όλο το σπίτι", "en": "Filtration for the whole house",
           "chips": [("Κουζίνα", "Kitchen"), ("Μπάνιο", "Bathroom"), ("Ντους", "Shower")], "photo": "pro_a800.jpg", "pos": "82% 60%"},
  "story": {"kicker": "Όλο το σπίτι · Whole house", "gr": "Ένα σύστημα,<br>κάθε βρύση", "en": "One system, every tap", "cta": "Ρωτήστε μας · 80010220",
            "photo": "real_1264.jpg", "pos": "50% 60%"},
  "caption": cap("""🏠 Φιλτράρισμα για όλο το σπίτι.

Ένα σύστημα στην κεντρική παροχή φιλτράρει το νερό πριν φτάσει σε κάθε βρύση: κουζίνα, μπάνιο και ντους.

Ρωτήστε μας τι χρειάζεται το σπίτι σας.""",
  """🏠 Filtration for the whole house.

A system on the main water supply filters the water before it reaches every tap: kitchen, bathroom and shower.

Ask us what your home needs.""", "#σπίτι #αποσκληρυντής")},

 {"id": "1212", "date": "Sat 12 Dec", "gr_date": "Σάββατο 12/12", "time": "11:00", "kind": "post", "title": "Καθαρό νερό για όλη την οικογένεια",
  "post": {"kicker": "Οικογένεια · Family", "gr": "Καθαρό νερό<br>για όλη την οικογένεια", "en": "Clean water for the whole family", "size": 80,
           "body": ("Για μαγείρεμα, καφέ, τσάι και για να πίνετε.", "For cooking, coffee, tea and drinking."), "photo": "full-image_kitchen-eco_4k_s.jpg", "pos": "62% 50%"},
  "story": {"kicker": "Ραντεβού · Book now", "gr": "Κλείστε<br>ραντεβού", "en": "Book your installation", "cta": "WhatsApp · 97 903057",
            "photo": "krany_Morion_101s_cover_4k_s.jpg", "pos": "50% 50%"},
  "caption": cap("""💧 Καθαρό νερό για όλη την οικογένεια.

Φιλτραρισμένο νερό από τη βρύση σας για μαγείρεμα, καφέ, τσάι και για να πίνετε. Κλείστε ραντεβού και ερχόμαστε εμείς να το εγκαταστήσουμε.""",
  """💧 Clean water for the whole family.

Filtered water from your own tap for cooking, coffee, tea and drinking. Book an appointment and we come to install it.""", "#οικογένεια #κουζίνα")},

 {"id": "1213", "date": "Sun 13 Dec", "gr_date": "Κυριακή 13/12", "time": "11:00", "kind": "carousel", "title": "Άλατα σε ολόκληρο το σπίτι;",
  "post": {"kicker": "Σκληρό νερό · Hard water", "gr": "Άλατα σε ολόκληρο<br>το σπίτι;", "en": "Limescale all over the house?",
           "chips": [("Βρύσες και ντουζιέρες", "Taps and showers"), ("Θερμοσίφωνας", "Water heater"), ("Πλυντήρια", "Washing machines")],
           "photo": "pro_a800_b.jpg", "pos": "78% 55%", "hp": 740},
  "slides": [
    {"cover": True, "kicker": "Σκληρό νερό · Hard water", "gr": "Άλατα σε ολόκληρο<br>το σπίτι;", "en": "Limescale all over the house?", "cta": "Σύρετε · Swipe →",
     "photo": "pro_a800_b.jpg", "pos": "78% 55%", "hp": 760},
    {"num": "01", "kicker": "Πού φαίνεται · Where it shows", "gr": "Βρύσες και ντουζιέρες", "en": "Taps and showers",
     "body": ("Λευκά σημάδια που ξαναβγαίνουν όσο κι αν καθαρίζετε.", "White marks that come back however much you clean.")},
    {"num": "02", "kicker": "Πού δεν φαίνεται · Where it hides", "gr": "Θερμοσίφωνας και σωλήνες", "en": "Water heater and pipes",
     "body": ("Τα άλατα μαζεύονται εκεί που δεν τα βλέπετε.", "Limescale builds up where you can't see it.")},
    {"num": "03", "kicker": "Συσκευές · Appliances", "gr": "Πλυντήρια και βραστήρας", "en": "Washing machines and kettle",
     "body": ("Κάθε συσκευή που ζεσταίνει νερό μαζεύει άλατα.", "Every appliance that heats water collects limescale.")},
    {"kicker": "Η λύση · The solution", "gr": "Αποσκληρυντής στην κεντρική παροχή", "en": "A softener on the main supply", "size": 64,
     "body": ("Προστατεύει όλο το σπίτι, από μία θέση.", "Protects the whole house, from one place."), "photo": "real_5997.jpg", "pos": "50% 62%", "ph": 560},
    cta("Ρωτήστε μας τι χρειάζεται το σπίτι σας", "Ask us what your home needs")],
  "story": {"kicker": "Σκληρό νερό · Hard water", "gr": "Άλατα παντού;<br>Υπάρχει λύση.", "en": "Limescale everywhere? There is a fix.", "cta": "Ρωτήστε μας · 80010220",
            "photo": "real_7720.jpg", "pos": "50% 60%"},
  "caption": cap("""💧 Άλατα σε ολόκληρο το σπίτι;

Το σκληρό νερό αφήνει άλατα παντού:
🚿 Βρύσες και ντουζιέρες
🔥 Θερμοσίφωνας και σωλήνες
🧺 Πλυντήρια και βραστήρας

Ο αποσκληρυντής στην κεντρική παροχή προστατεύει όλο το σπίτι. Ρωτήστε μας τι χρειάζεται το δικό σας.""",
  """💧 Limescale all over the house?

Hard water leaves limescale everywhere:
🚿 Taps and showers
🔥 Water heater and pipes
🧺 Washing machines and kettle

A softener on the main supply protects the whole house. Ask us what your home needs.""", "#αποσκληρυντής #σκληρόνερό #άλατα")},

 {"id": "1214", "date": "Mon 14 Dec", "gr_date": "Δευτέρα 14/12", "time": "18:30", "kind": "carousel", "title": "Η εγκατάσταση σε 3 βήματα",
  "post": {"kicker": "Εγκατάσταση · Installation", "gr": "Η εγκατάσταση<br>σε 3 βήματα", "en": "Installation in 3 steps",
           "chips": [("1 Έλεγχος", "Check"), ("2 Εγκατάσταση", "Install"), ("3 Υπενθύμιση", "Reminder")], "photo": "real_2217.jpg", "pos": "50% 55%"},
  "slides": [
    {"cover": True, "kicker": "Εγκατάσταση · Installation", "gr": "Η εγκατάσταση<br>σε 3 βήματα", "en": "Installation in 3 steps", "cta": "Σύρετε · Swipe →",
     "photo": "real_2217.jpg", "pos": "50% 55%"},
    {"num": "01", "kicker": "Βήμα 1 · Step 1", "gr": "Ελέγχουμε το νερό σας", "en": "We check your water",
     "body": ("Και σας προτείνουμε το σωστό σύστημα.", "And suggest the right system for you.")},
    {"kicker": "Βήμα 2 · Step 2", "gr": "Το εγκαθιστούμε εμείς", "en": "We install it for you", "num": "02",
     "body": ("Τακτοποιημένα, από δικό μας τεχνικό.", "Neatly, by our own technician."), "photo": "real_0005.jpg", "pos": "60% 60%", "ph": 480},
    {"num": "03", "kicker": "Βήμα 3 · Step 3", "gr": "Σας δείχνουμε πώς δουλεύει", "en": "We show you how it works", "size": 70,
     "body": ("Και σας θυμίζουμε πότε αλλάζει το ανταλλακτικό φίλτρο.", "And remind you when the replacement filter is due.")},
    cta("Κλείστε ραντεβού", "Book your installation")],
  "story": {"kicker": "Εγκατάσταση · Installation", "gr": "Ερχόμαστε<br>εμείς σε εσάς", "en": "We come to you, anywhere in Cyprus", "cta": "WhatsApp · 97 903057",
            "photo": "katalog_ECO_Pro_final_4k_s.jpg", "pos": "70% 50%"},
  "caption": cap("""🔧 Πώς γίνεται η εγκατάσταση:

1️⃣ Ελέγχουμε το νερό σας και σας προτείνουμε το σωστό σύστημα
2️⃣ Το εγκαθιστούμε εμείς
3️⃣ Σας δείχνουμε πώς δουλεύει και σας θυμίζουμε πότε αλλάζει το ανταλλακτικό φίλτρο""",
  """🔧 What happens when we install:

1️⃣ We check your water and suggest the right system
2️⃣ We install it for you
3️⃣ We show you how it works and remind you when the replacement filter is due""", "#εγκατάσταση #σέρβις")},
]

ASK = "Ρωτήστε μας · 80010220"; WA = "WhatsApp · 97 903057"

W2 = [
 {"id": "1215", "x": True, "date": "Tue 15 Dec", "gr_date": "Τρίτη 15/12", "time": "18:30", "kind": "reel", "title": "VIDEO · 3 λάθη με τα φίλτρα νερού", "reel": "r_1215.mp4",
  "story": {"kicker": "Συμβουλή · Tip", "gr": "Κάνετε κάποιο<br>από τα 3 λάθη;", "en": "Are you making one of the 3 mistakes?", "cta": ASK, "photo": "full-image_kitchen-eco_4k_s.jpg", "pos": "62% 50%"},
  "caption": cap("""⚠️ 3 λάθη με τα φίλτρα νερού:

1️⃣ Ξεχνάτε να αλλάξετε το ανταλλακτικό φίλτρο
2️⃣ Βάζετε φίλτρο που δεν ταιριάζει στο νερό σας
3️⃣ Κάνετε την εγκατάσταση χωρίς τεχνικό

Εμείς φροντίζουμε για όλα: εγκατάσταση, σέρβις και ανταλλακτικά φίλτρα.""",
  """⚠️ 3 common water-filter mistakes:

1️⃣ Forgetting to change the replacement filter
2️⃣ Choosing a filter that doesn't suit your water
3️⃣ Installing it without a technician

We take care of it all: installation, service and replacement filters.""", "#ανταλλακτικόφίλτρο #συμβουλές")},

 {"id": "1216", "x": True, "date": "Wed 16 Dec", "gr_date": "Τετάρτη 16/12", "time": "18:30", "kind": "post", "title": "Ένα δώρο για όλο τον χρόνο",
  "post": {"kicker": "Γιορτές · Holidays", "gr": "Ένα δώρο για<br>όλο τον χρόνο", "en": "A gift that lasts all year",
           "body": ("Καθαρό νερό στο σπίτι, κάθε μέρα.", "Clean water at home, every day."), "photo": "krany_Morion_101s_cover_4k_s.jpg", "pos": "50% 50%"},
  "story": {"kicker": "Γιορτές · Holidays", "gr": "Ιδέα για δώρο<br>στο σπίτι;", "en": "A gift idea for the home?", "cta": WA, "photo": "katalog_ECO_Pro_final_4k_s.jpg", "pos": "70% 50%"},
  "caption": cap("""🎁 Ένα δώρο που μένει όλο τον χρόνο: καθαρό νερό στο σπίτι.

Ένα φίλτρο νερού για την οικογένειά σας ή για κάποιον που αγαπάτε. Το εγκαθιστούμε εμείς, πριν ή μετά τις γιορτές.""",
  """🎁 A gift that lasts all year: clean water at home.

A water filter for your family or for someone you love. We install it for you, before or after the holidays.""", "#δώρο #Χριστούγεννα")},

 {"id": "1217", "x": True, "date": "Thu 17 Dec", "gr_date": "Πέμπτη 17/12", "time": "18:30", "kind": "reel", "title": "VIDEO · Ποιο φίλτρο μου ταιριάζει;", "reel": "r_1217.mp4",
  "story": {"kicker": "Ερώτηση · Question", "gr": "Δεν είστε<br>σίγουροι;", "en": "Not sure which filter you need? Ask us.", "cta": ASK, "photo": "aq_kitchen_ro.jpg", "pos": "60% 50%"},
  "caption": cap("""🤔 Ποιο φίλτρο μου ταιριάζει;

💧 Θέλετε καλύτερη γεύση στο πόσιμο νερό → φίλτρο κάτω από τον νεροχύτη
💧 Θέλετε το πιο λεπτό φιλτράρισμα → αντίστροφη όσμωση
🏠 Θέλετε λιγότερα άλατα σε όλο το σπίτι → αποσκληρυντής

Δεν είστε σίγουροι; Ρωτήστε μας.""",
  """🤔 Which filter is right for me?

💧 Better-tasting drinking water → under-sink filter
💧 The finest filtration → reverse osmosis
🏠 Less limescale in the whole house → water softener

Not sure? Just ask us.""", "#αντίστροφηόσμωση #αποσκληρυντής")},

 {"id": "1218", "x": True, "date": "Fri 18 Dec", "gr_date": "Παρασκευή 18/12", "time": "18:30", "kind": "carousel", "title": "Γιορτινό τραπέζι με φιλτραρισμένο νερό",
  "post": {"kicker": "Γιορτές · Holidays", "gr": "Γιορτινό τραπέζι<br>με φιλτραρισμένο νερό", "en": "A festive table with filtered water", "size": 78,
           "chips": [("Μαγείρεμα", "Cooking"), ("Καφές και τσάι", "Coffee and tea"), ("Παγάκια", "Ice")], "photo": "aq_cooking.jpg", "pos": "50% 30%", "hp": 760},
  "slides": [
    {"cover": True, "kicker": "Γιορτές · Holidays", "gr": "Γιορτινό τραπέζι<br>με φιλτραρισμένο νερό", "en": "A festive table with filtered water", "size": 78, "cta": "Σύρετε · Swipe →",
     "photo": "aq_cooking.jpg", "pos": "50% 30%", "hp": 760},
    {"num": "01", "kicker": "Στην κουζίνα · In the kitchen", "gr": "Μαγείρεμα", "en": "Cooking",
     "body": ("Σούπες, ζυμαρικά, ρύζι: το νερό είναι το πρώτο υλικό.", "Soups, pasta, rice: water is the first ingredient."), "photo": "aq_kitchen.jpg", "pos": "50% 60%"},
    {"num": "02", "kicker": "Για τους καλεσμένους · For your guests", "gr": "Καφές και τσάι", "en": "Coffee and tea",
     "body": ("Καθαρή γεύση, χωρίς οσμή χλωρίου.", "A clean taste, without the smell of chlorine.")},
    {"num": "03", "kicker": "Στα ποτά · In your drinks", "gr": "Παγάκια", "en": "Ice cubes",
     "body": ("Φτιαγμένα με φιλτραρισμένο νερό.", "Made with filtered water.")},
    {"num": "04", "kicker": "Στο τραπέζι · On the table", "gr": "Νερό από τη βρύση σας", "en": "Water from your own tap",
     "body": ("Χωρίς να κουβαλάτε μπουκάλια.", "With no bottles to carry.")},
    cta("Καθαρό νερό πριν τις γιορτές;", "Clean water before the holidays?")],
  "story": {"kicker": "Γιορτές · Holidays", "gr": "Έτοιμοι για<br>το γιορτινό<br>τραπέζι;", "en": "Ready for the festive table?", "cta": ASK, "photo": "aq_kitchen.jpg", "pos": "50% 50%"},
  "caption": cap("""🎄 Γιορτινό τραπέζι με φιλτραρισμένο νερό:

🍲 Μαγείρεμα
☕ Καφές και τσάι για τους καλεσμένους
🧊 Παγάκια
💧 Νερό στο τραπέζι από τη βρύση σας, χωρίς να κουβαλάτε μπουκάλια""",
  """🎄 A festive table with filtered water:

🍲 Cooking
☕ Coffee and tea for your guests
🧊 Ice cubes
💧 Water on the table from your own tap, with no bottles to carry""", "#Χριστούγεννα #κουζίνα")},

 {"id": "1219", "x": True, "date": "Sat 19 Dec", "gr_date": "Σάββατο 19/12", "time": "11:00", "kind": "post", "title": "RO-101S: το πιο λεπτό φιλτράρισμα",
  "post": {"kicker": "Αντίστροφη όσμωση · Reverse osmosis", "gr": "RO-101S: το πιο<br>λεπτό φιλτράρισμα", "en": "RO-101S: our finest filtration", "size": 80,
           "chips": [("Κάτω από τον νεροχύτη", "Under the sink"), ("Δική του βρύση", "Its own tap"), ("Δεξαμενή 5 L", "5 L tank")],
           "photo": "katalog_Morion_101s_final_4k_s.jpg", "pos": "50% 55%", "hp": 760},
  "story": {"kicker": "Αντίστροφη όσμωση · Reverse osmosis", "gr": "Αντίστροφη<br>όσμωση στην<br>κουζίνα σας", "en": "Reverse osmosis in your kitchen", "cta": ASK, "photo": "krany_Morion_101s_cover_4k_s.jpg", "pos": "50% 50%"},
  "caption": cap("""💧 RO-101S: αντίστροφη όσμωση για το πόσιμο νερό σας.

Μπαίνει κάτω από τον νεροχύτη και έχει δική του βρύση και δεξαμενή 5 λίτρων. Το νερό περνά από μεμβράνη αντίστροφης όσμωσης και στο τέλος από φίλτρο που του ξαναδίνει μέταλλα.

Για το ανταλλακτικό φίλτρο: ερχόμαστε εμείς ή το παραγγέλνετε online.""",
  """💧 RO-101S: reverse osmosis for your drinking water.

It fits under the sink and has its own tap and a 5-litre tank. The water passes through a reverse osmosis membrane and, at the end, a filter that adds minerals back.

For the replacement filter: we come to you, or you order it online.""", "#αντίστροφηόσμωση #reverseosmosis")},

 {"id": "1220", "x": True, "date": "Sun 20 Dec", "gr_date": "Κυριακή 20/12", "time": "11:00", "kind": "post", "title": "Φεύγετε για τις γιορτές;",
  "post": {"kicker": "Συμβουλή · Tip", "gr": "Φεύγετε για<br>τις γιορτές;", "en": "Going away for the holidays?",
           "body": ("Όταν γυρίσετε, αφήστε το φιλτραρισμένο νερό να τρέξει λίγα λεπτά.", "When you're back, let the filtered water run for a few minutes."),
           "photo": "katalog_ECO_Pro_final_4k_s.jpg", "pos": "70% 50%"},
  "story": {"kicker": "Συμβουλή · Tip", "gr": "Λείπατε<br>μέρες;", "en": "Been away? Let the filtered water run for a few minutes.", "cta": ASK, "photo": "full-image_kitchen-eco_4k_s.jpg", "pos": "62% 50%"},
  "caption": cap("""🧳 Φεύγετε για τις γιορτές;

Αν το φίλτρο μείνει μέρες χωρίς χρήση, όταν γυρίσετε αφήστε το φιλτραρισμένο νερό να τρέξει λίγα λεπτά πριν το πιείτε.

Έχετε απορία για το δικό σας σύστημα; Ρωτήστε μας.""",
  """🧳 Going away for the holidays?

If the filter is not used for several days, let the filtered water run for a few minutes when you return, before you drink it.

A question about your own system? Just ask us.""", "#συμβουλές")},

 {"id": "1221", "x": True, "date": "Mon 21 Dec", "gr_date": "Δευτέρα 21/12", "time": "18:30", "kind": "post", "title": "Αποσκληρυντές S550 · S800 · S1000",
  "post": {"kicker": "Αποσκληρυντές · Softeners", "gr": "S550 · S800 · S1000", "en": "Three sizes of softener for less limescale at home", "size": 84,
           "chips": [("Για όλο το σπίτι", "Whole house"), ("Σίδηρος και μαγγάνιο", "Iron and manganese"), ("Αναγέννηση με αλάτι", "Regenerates with salt")],
           "photo": "real_5997.jpg", "pos": "50% 62%", "hp": 760},
  "story": {"kicker": "Αποσκληρυντές · Softeners", "gr": "Ποιο μέγεθος<br>για το σπίτι σας;", "en": "Which size for your home?", "cta": ASK, "photo": "real_0853.jpg", "pos": "50% 60%"},
  "caption": cap("""🏠 Αποσκληρυντές Aquaphor S550, S800 και S1000.

Μπαίνουν στην κεντρική παροχή και μειώνουν τη σκληρότητα του νερού σε όλο το σπίτι. Αφαιρούν επίσης σίδηρο και μαγγάνιο, και αναγεννιούνται με ταμπλέτες αλατιού.

Πείτε μας για το σπίτι σας και σας προτείνουμε το σωστό μέγεθος.""",
  """🏠 Aquaphor water softeners S550, S800 and S1000.

They go on the main supply and reduce water hardness in the whole house. They also remove iron and manganese, and regenerate with salt tablets.

Tell us about your home and we suggest the right size.""", "#αποσκληρυντής #σκληρόνερό #άλατα")},
]

W3 = [
 {"id": "1222", "x": True, "date": "Tue 22 Dec", "gr_date": "Τρίτη 22/12", "time": "18:30", "kind": "reel", "title": "VIDEO · Ο αποσκληρυντής χωράει παντού", "reel": "r_1222.mp4",
  "story": {"kicker": "Εγκαταστάσεις · Installations", "gr": "Χωράει<br>παντού", "en": "A softener fits anywhere", "cta": ASK, "photo": "real_2216.jpg", "pos": "50% 55%"},
  "caption": cap("""🏡 Ο αποσκληρυντής χωράει παντού.

Στον κήπο, στην ταράτσα, σε ένα ντουλάπι ή σε μια γωνιά του σπιτιού. Αυτές είναι πραγματικές εγκαταστάσεις μας σε σπίτια στην Κύπρο.

Βρίσκουμε μαζί τη θέση για το δικό σας σπίτι.""",
  """🏡 A water softener fits anywhere.

In the garden, on the roof, in a cabinet or in a corner of the house. These are real installations of ours in homes in Cyprus.

Together we find the right spot for your home.""", "#αποσκληρυντής #εγκατάσταση")},

 {"id": "1223", "x": True, "date": "Wed 23 Dec", "gr_date": "Τετάρτη 23/12", "time": "18:30", "kind": "post", "title": "ECO Pro: καθαρό νερό από τη βρύση",
  "post": {"kicker": "Πόσιμο νερό · Drinking water", "gr": "ECO Pro: καθαρό<br>νερό από τη βρύση", "en": "ECO Pro: clean drinking water on tap", "size": 80,
           "chips": [("Κάτω από τον νεροχύτη", "Under the sink"), ("3 ανταλλακτικά φίλτρα", "3 replacement filters"), ("Κρατά τα μέταλλα", "Keeps the minerals")],
           "photo": "full-image_kitchen-eco_4k_s.jpg", "pos": "62% 50%", "hp": 760},
  "story": {"kicker": "Πόσιμο νερό · Drinking water", "gr": "ECO Pro<br>στην κουζίνα σας", "en": "ECO Pro in your kitchen", "cta": ASK, "photo": "katalog_ECO_Pro_final_4k_s.jpg", "pos": "70% 50%"},
  "caption": cap("""🚰 ECO Pro: φίλτρο πόσιμου νερού κάτω από τον νεροχύτη, με δική του βρύση.

Μειώνει χλώριο, οργανικές ενώσεις, βαρέα μέταλλα και βακτήρια, και κρατά τα μέταλλα του νερού.

Για τα ανταλλακτικά φίλτρα: ερχόμαστε εμείς ή τα παραγγέλνετε online.""",
  """🚰 ECO Pro: a drinking-water filter under the sink, with its own tap.

It reduces chlorine, organic compounds, heavy metals and bacteria, and keeps the minerals in the water.

For the replacement filters: we come to you, or you order them online.""", "#πόσιμονερό #κουζίνα")},

 {"id": "1224", "x": True, "date": "Thu 24 Dec", "gr_date": "Πέμπτη 24/12", "time": "11:00", "kind": "post", "title": "Καλά Χριστούγεννα",
  "post": {"plain": True, "kicker": "Γιορτές · Holidays", "gr": "Καλά<br>Χριστούγεννα!", "en": "Merry Christmas from Aquaphor Cyprus", "size": 130,
           "body": ("Υγεία, χαρά και καθαρό νερό σε κάθε σπίτι.", "Health, joy and clean water in every home.")},
  "story": {"plain": True, "kicker": "Γιορτές · Holidays", "gr": "Καλά<br>Χριστούγεννα!", "en": "Merry Christmas from Aquaphor Cyprus", "size": 130,
            "body": ("Υγεία, χαρά και καθαρό νερό σε κάθε σπίτι.", "Health, joy and clean water in every home.")},
  "caption": f"🎄 Καλά Χριστούγεννα από την Aquaphor Cyprus!\n\nΥγεία, χαρά και καθαρό νερό σε κάθε σπίτι.\n\n—\n\n🎄 Merry Christmas from Aquaphor Cyprus!\n\nHealth, joy and clean water in every home.\n\n{BASE} #ΚαλάΧριστούγεννα"},

 {"id": "1227", "x": True, "date": "Sun 27 Dec", "gr_date": "Κυριακή 27/12", "time": "11:00", "kind": "carousel", "title": "5 σημάδια ότι έχετε σκληρό νερό",
  "post": {"kicker": "Σκληρό νερό · Hard water", "gr": "5 σημάδια ότι<br>έχετε σκληρό νερό", "en": "5 signs you have hard water",
           "chips": [("Λευκά σημάδια", "White marks"), ("Άλατα στον βραστήρα", "Scale in the kettle"), ("Θαμπά ποτήρια", "Cloudy glasses")],
           "photo": "real_7254.jpg", "pos": "50% 60%", "hp": 740},
  "slides": [
    {"cover": True, "kicker": "Σκληρό νερό · Hard water", "gr": "5 σημάδια ότι<br>έχετε σκληρό νερό", "en": "5 signs you have hard water", "cta": "Σύρετε · Swipe →", "photo": "real_7254.jpg", "pos": "50% 60%", "hp": 760},
    {"num": "01", "kicker": "Στο μπάνιο · In the bathroom", "gr": "Λευκά σημάδια σε βρύσες και ντουζιέρα", "en": "White marks on taps and shower", "size": 64},
    {"num": "02", "kicker": "Στην κουζίνα · In the kitchen", "gr": "Άλατα στον βραστήρα", "en": "Limescale in the kettle"},
    {"num": "03", "kicker": "Στο πλυντήριο πιάτων · In the dishwasher", "gr": "Θαμπά ποτήρια", "en": "Cloudy glasses"},
    {"num": "04", "kicker": "Στο πλύσιμο · When washing", "gr": "Το σαπούνι δεν αφρίζει εύκολα", "en": "Soap doesn't lather easily", "size": 68},
    {"num": "05", "kicker": "Στα ρούχα · In the laundry", "gr": "Ρούχα σκληρά μετά το πλύσιμο", "en": "Stiff clothes after washing", "size": 68},
    {"kicker": "Η λύση · The solution", "gr": "Αποσκληρυντής στην κεντρική παροχή", "en": "A softener on the main supply", "size": 64,
     "body": ("Λιγότερα άλατα σε όλο το σπίτι.", "Less limescale in the whole house."), "photo": "real_1264.jpg", "pos": "50% 62%", "ph": 560},
    cta("Τα αναγνωρίζετε; Ρωτήστε μας", "Sound familiar? Ask us", None)],
  "story": {"kicker": "Σκληρό νερό · Hard water", "gr": "Έχετε<br>σκληρό νερό;", "en": "Do you have hard water? See the 5 signs.", "cta": ASK, "photo": "real_7721.jpg", "pos": "50% 60%"},
  "caption": cap("""🔎 5 σημάδια ότι έχετε σκληρό νερό:

1️⃣ Λευκά σημάδια σε βρύσες και ντουζιέρα
2️⃣ Άλατα στον βραστήρα
3️⃣ Θαμπά ποτήρια από το πλυντήριο πιάτων
4️⃣ Το σαπούνι δεν αφρίζει εύκολα
5️⃣ Ρούχα σκληρά μετά το πλύσιμο

Η λύση: αποσκληρυντής στην κεντρική παροχή, για λιγότερα άλατα σε όλο το σπίτι.""",
  """🔎 5 signs you have hard water:

1️⃣ White marks on taps and shower
2️⃣ Limescale in the kettle
3️⃣ Cloudy glasses from the dishwasher
4️⃣ Soap doesn't lather easily
5️⃣ Stiff clothes after washing

The fix: a softener on the main supply, for less limescale in the whole house.""", "#αποσκληρυντής #σκληρόνερό #άλατα")},

 {"id": "1228", "x": True, "date": "Mon 28 Dec", "gr_date": "Δευτέρα 28/12", "time": "18:30", "kind": "post", "title": "Νέα χρονιά, καθαρό νερό",
  "post": {"kicker": "Νέα χρονιά · New year", "gr": "Νέα χρονιά,<br>καθαρό νερό", "en": "New year, clean water",
           "body": ("Κλείστε τώρα το ραντεβού σας για τον Ιανουάριο.", "Book your January appointment now."), "photo": "krany_Morion_101s_cover_4k_s.jpg", "pos": "50% 50%"},
  "story": {"kicker": "Νέα χρονιά · New year", "gr": "Ραντεβού για<br>τον Ιανουάριο;", "en": "An appointment for January?", "cta": WA, "photo": "aq_kitchen_ro.jpg", "pos": "60% 50%"},
  "caption": cap("""✨ Νέα χρονιά, καθαρό νερό.

Ξεκινήστε το 2027 με φιλτραρισμένο νερό στο σπίτι. Κλείστε τώρα το ραντεβού σας για τον Ιανουάριο και ερχόμαστε εμείς για την εγκατάσταση.""",
  """✨ New year, clean water.

Start 2027 with filtered water at home. Book your January appointment now and we come to install it.""", "#νέαχρονιά #2027")},

 {"id": "0101", "x": True, "date": "Fri 1 Jan", "gr_date": "Παρασκευή 1/1", "time": "11:00", "kind": "post", "title": "Καλή Χρονιά",
  "post": {"plain": True, "kicker": "2027", "gr": "Καλή<br>Χρονιά!", "en": "Happy New Year from Aquaphor Cyprus", "size": 150,
           "body": ("Σας ευχαριστούμε για την εμπιστοσύνη.", "Thank you for your trust.")},
  "story": {"plain": True, "kicker": "2027", "gr": "Καλή<br>Χρονιά!", "en": "Happy New Year from Aquaphor Cyprus", "size": 150,
            "body": ("Σας ευχαριστούμε για την εμπιστοσύνη.", "Thank you for your trust.")},
  "caption": f"🎉 Καλή Χρονιά από την Aquaphor Cyprus!\n\nΣας ευχαριστούμε για την εμπιστοσύνη. Υγεία και καθαρό νερό σε κάθε σπίτι το 2027.\n\n—\n\n🎉 Happy New Year from Aquaphor Cyprus!\n\nThank you for your trust. Health and clean water in every home in 2027.\n\n{BASE} #ΚαλήΧρονιά"},
]

DAYS = W1 + W2 + W3
