"""Aquaphor Cyprus content, 30 Dec 2026 and 3-31 Jan 2027 (every other day). Checked against PRODUCTS.md.
1 Jan 2027 (ID 0101) was made earlier and is not in this file."""
C = "📞 80010220 · WhatsApp +357 97 903057"
BASE = "#AquaphorCyprus #φίλτρανερού #καθαρόνερό #Κύπρος #Cyprus #waterfilter"
ASK = "Ρωτήστε μας · 80010220"; WA = "WhatsApp · 97 903057"

def cap(gr, en, tags=""):
    return f"{gr.strip()}\n{C}\n\n—\n\n{en.strip()}\n{C}\n\n{BASE} {tags}".strip()

def cta(gr="Μιλήστε μας σήμερα", en="Talk to us today", body=None):
    d = {"kicker": "Επικοινωνία · Contact", "gr": gr, "en": en, "contact": True, "size": 80}
    if body: d["body"] = body
    return d

BOTH = ("Ερχόμαστε εμείς ή το παραγγέλνετε online.", "We come to you, or you order it online.")

DAYS = [
 {"id": "1230", "date": "Wed 30 Dec", "kind": "post", "title": "Πριν το 2027: έλεγχος φίλτρου",
  "post": {"kicker": "Ανταλλακτικά · Replacements", "gr": "Πριν το 2027:<br>πότε αλλάξατε<br>το φίλτρο;", "en": "Before 2027: when did you last change your filter?", "size": 80,
           "body": BOTH, "photo": "real_2784.jpg", "pos": "50% 60%", "hp": 780},
  "story": {"kicker": "Ανταλλακτικά · Replacements", "gr": "Νέα χρονιά,<br>νέο ανταλλακτικό<br>φίλτρο", "en": "New year, new replacement filter", "cta": WA,
            "photo": "real_2310.jpg", "pos": "50% 45%"},
  "caption": cap("""🗓 Πριν μπει το 2027: πότε αλλάξατε τελευταία φορά το ανταλλακτικό φίλτρο σας;

Αν δεν το θυμάστε, ίσως ήρθε η ώρα. Ερχόμαστε εμείς και το αλλάζουμε, ή το παραγγέλνετε online και το αλλάζετε μόνοι σας.""",
  """🗓 Before 2027 arrives: when did you last change your replacement filter?

If you can't remember, it may be time. We come and change it for you, or you order it online and change it yourself.""", "#ανταλλακτικόφίλτρο")},

 {"id": "0103", "date": "Sun 3 Jan", "kind": "reel", "title": "VIDEO · Νέα χρονιά, λιγότερα άλατα", "reel": "r_0103.mp4",
  "story": {"kicker": "Όλο το σπίτι · Whole house", "gr": "Νέα χρονιά,<br>λιγότερα άλατα", "en": "New year, less limescale", "cta": ASK,
            "photo": "real_7720.jpg", "pos": "50% 55%"},
  "caption": cap("""✨ Νέα χρονιά, λιγότερα άλατα.

Πραγματικές εγκαταστάσεις αποσκληρυντή σε σπίτια στην Κύπρο. Ο αποσκληρυντής μπαίνει στην κεντρική παροχή και προστατεύει όλο το σπίτι: βρύσες, ντους, θερμοσίφωνα και πλυντήρια.

Το εγκαθιστούμε εμείς και ερχόμαστε και για το σέρβις.""",
  """✨ New year, less limescale.

Real water softener installations in homes in Cyprus. The softener goes on the main supply and protects the whole house: taps, shower, water heater and washing machines.

We install it, and we come back for the service too.""", "#αποσκληρυντής #σκληρόνερό #άλατα")},

 {"id": "0105", "date": "Tue 5 Jan", "kind": "carousel", "title": "Χειμώνας και άλατα",
  "slides": [
    {"cover": True, "kicker": "Χειμώνας · Winter", "gr": "Χειμώνας:<br>περισσότερο ζεστό<br>νερό, περισσότερα<br>άλατα;", "en": "Winter: more hot water, more limescale?", "size": 74,
     "cta": "Σύρετε · Swipe →", "photo": "pro_a800.jpg", "pos": "68% 60%", "hp": 760},
    {"num": "01", "kicker": "Θερμοσίφωνας · Water heater", "gr": "Τα άλατα μαζεύονται<br>στον θερμοσίφωνα", "en": "Limescale builds up in the water heater",
     "photo": "real_5997.jpg", "pos": "50% 40%", "ph": 470},
    {"num": "02", "kicker": "Βρύσες & ντους · Taps & shower", "gr": "Λευκά σημάδια<br>σε βρύσες και ντους", "en": "White marks on taps and shower",
     "photo": "real_7254.jpg", "pos": "50% 45%", "ph": 470},
    {"num": "03", "kicker": "Η λύση · The fix", "gr": "Αποσκληρυντής<br>στην κεντρική παροχή", "en": "A softener on the main supply, for the whole house",
     "photo": "real_1264.jpg", "pos": "50% 45%", "ph": 470},
    cta("Θέλετε λιγότερα άλατα;", "Want less limescale?")],
  "story": {"kicker": "Χειμώνας · Winter", "gr": "Λιγότερα άλατα<br>όλο τον χειμώνα", "en": "Less limescale all winter", "cta": ASK,
            "photo": "pro_a800_b.jpg", "pos": "30% 60%"},
  "caption": cap("""❄️ Τον χειμώνα χρησιμοποιούμε περισσότερο ζεστό νερό. Με σκληρό νερό, αυτό σημαίνει περισσότερα άλατα:

1⃣ Στον θερμοσίφωνα
2⃣ Σε βρύσες και ντους
3⃣ Στα πλυντήρια

Η λύση: αποσκληρυντής στην κεντρική παροχή, για λιγότερα άλατα σε όλο το σπίτι. Σύρετε για να δείτε πραγματικές εγκαταστάσεις μας.""",
  """❄️ In winter we use more hot water. With hard water, that means more limescale:

1⃣ In the water heater
2⃣ On taps and shower
3⃣ In the washing machines

The fix: a softener on the main supply, for less limescale in the whole house. Swipe to see real installations of ours.""", "#αποσκληρυντής #σκληρόνερό #άλατα #χειμώνας")},

 {"id": "0107", "date": "Thu 7 Jan", "kind": "post", "title": "Δεν σας αφήνουμε μετά την εγκατάσταση",
  "post": {"kicker": "Σέρβις · After-sales", "gr": "Δεν σας αφήνουμε<br>μετά την<br>εγκατάσταση", "en": "We don't leave after the installation", "size": 78,
           "chips": [("Σέρβις", "Service visits"), ("Υπενθύμιση", "Reminders"), ("Online", "Order online")],
           "photo": "real_0005.jpg", "pos": "50% 35%", "hp": 780},
  "story": {"kicker": "Σέρβις · After-sales", "gr": "Είμαστε εδώ<br>και μετά", "en": "We're here after the installation too", "cta": WA,
            "photo": "real_0005.jpg", "pos": "55% 40%"},
  "caption": cap("""🔧 Δεν σας αφήνουμε μετά την εγκατάσταση.

✅ Σας θυμίζουμε πότε είναι η ώρα για ανταλλακτικό φίλτρο
✅ Ερχόμαστε εμείς για σέρβις και αλλαγή
✅ Ή παραγγέλνετε το ανταλλακτικό φίλτρο online

Ένα σύστημα φίλτρων θέλει φροντίδα. Τη φροντίδα την αναλαμβάνουμε εμείς.""",
  """🔧 We don't leave after the installation.

✅ We remind you when it's time for a replacement filter
✅ We come to you for service and the change
✅ Or you order the replacement filter online

A filter system needs care. We take care of it.""", "#σέρβις #ανταλλακτικόφίλτρο")},

 {"id": "0109", "date": "Sat 9 Jan", "kind": "reel", "title": "VIDEO · Ώρα για ανταλλακτικό φίλτρο", "reel": "r_0109.mp4",
  "story": {"kicker": "Ανταλλακτικά · Replacements", "gr": "Εμείς ή<br>online;", "en": "We change it, or you order it online", "cta": WA,
            "photo": "real_0241.jpg", "pos": "50% 55%"},
  "caption": cap("""🔄 Ήρθε η ώρα για ανταλλακτικό φίλτρο;

Σας θυμίζουμε εμείς. Μετά διαλέγετε: ερχόμαστε και το αλλάζουμε στον χώρο σας, ή το παραγγέλνετε online.""",
  """🔄 Time for a replacement filter?

We remind you. Then you choose: we come and change it at your place, or you order it online.""", "#ανταλλακτικόφίλτρο #σέρβις")},

 {"id": "0111", "date": "Mon 11 Jan", "kind": "post", "title": "Ο αποσκληρυντής θέλει αλάτι",
  "post": {"kicker": "Αποσκληρυντής · Softener", "gr": "Ελέγξατε<br>το αλάτι;", "en": "Have you checked the salt?", "size": 96,
           "body": ("Ο αποσκληρυντής δουλεύει με ταμπλέτες αλατιού.", "The softener works with salt tablets."),
           "photo": "real_5551.jpg", "pos": "50% 62%", "hp": 800},
  "story": {"kicker": "Αποσκληρυντής · Softener", "gr": "Ελέγξτε<br>το αλάτι", "en": "Check the salt in your softener", "cta": ASK,
            "photo": "real_5551.jpg", "pos": "50% 60%"},
  "caption": cap("""🧂 Έχετε αποσκληρυντή; Ελέγξατε το αλάτι;

Ο αποσκληρυντής δεν έχει ανταλλακτικό φίλτρο: δουλεύει με ταμπλέτες αλατιού. Ανοίξτε το καπάκι και δείτε αν χρειάζεται συμπλήρωμα.

Για ταμπλέτες αλατιού ή σέρβις, στείλτε μας μήνυμα.""",
  """🧂 Do you have a water softener? Have you checked the salt?

A softener has no replacement filter: it works with salt tablets. Open the lid and see if it needs topping up.

For salt tablets or a service visit, send us a message.""", "#αποσκληρυντής #άλατα")},

 {"id": "0113", "date": "Wed 13 Jan", "kind": "carousel", "title": "RO-101S: νερό για πόσιμο από τη βρύση σας",
  "slides": [
    {"cover": True, "kicker": "Πόσιμο νερό · Drinking water", "gr": "RO-101S:<br>φιλτράρισμα<br>κάτω από τον<br>νεροχύτη", "en": "RO-101S: filtration under your kitchen sink", "size": 76,
     "cta": "Σύρετε · Swipe →", "photo": "katalog_Morion_101s_final_4k_s.jpg", "pos": "55% 70%", "hp": 760},
    {"num": "01", "kicker": "Αντίστροφη όσμωση · Reverse osmosis", "gr": "Το πιο λεπτό<br>φιλτράρισμα", "en": "The finest filtration, for your drinking water",
     "photo": "real_2431.jpg", "pos": "50% 45%", "ph": 470},
    {"num": "02", "kicker": "Δική του βρύση · Its own tap", "gr": "Δική του βρύση<br>και δοχείο 5 λίτρων", "en": "Its own tap and a 5 L tank",
     "photo": "krany_Morion_101s_cover_4k_s.jpg", "pos": "45% 55%", "ph": 470},
    {"num": "03", "kicker": "Ανταλλακτικά · Replacements", "gr": "K5 · K2 · RO-50S · K7M", "en": "Its replacement filters: we change them, or you order online",
     "photo": "real_2784.jpg", "pos": "50% 60%", "ph": 470},
    cta("Θέλετε RO-101S;", "Interested in the RO-101S?")],
  "story": {"kicker": "Πόσιμο νερό · Drinking water", "gr": "Φιλτραρισμένο<br>νερό από<br>τη βρύση σας", "en": "Filtered drinking water from its own tap", "cta": ASK,
            "photo": "katalog_Morion_101s_final_4k_s.jpg", "pos": "55% 60%"},
  "caption": cap("""💧 RO-101S: αντίστροφη όσμωση κάτω από τον νεροχύτη.

✅ Το πιο λεπτό φιλτράρισμα για το πόσιμο νερό
✅ Δική του βρύση και δοχείο 5 λίτρων
✅ Ανταλλακτικά φίλτρα K5, K2, RO-50S και K7M: ερχόμαστε εμείς ή τα παραγγέλνετε online

Το RO-101S είναι για το νερό της κουζίνας. Για άλατα σε όλο το σπίτι, ρωτήστε μας για αποσκληρυντή.""",
  """💧 RO-101S: reverse osmosis under the kitchen sink.

✅ The finest filtration for your drinking water
✅ Its own tap and a 5 L tank
✅ Replacement filters K5, K2, RO-50S and K7M: we come to change them, or you order them online

The RO-101S is for kitchen drinking water. For limescale in the whole house, ask us about a softener.""", "#RO101S #αντίστροφηόσμωση #πόσιμονερό")},

 {"id": "0115", "date": "Fri 15 Jan", "kind": "reel", "title": "VIDEO · Πριν φτάσει το νερό στις βρύσες", "reel": "r_0115.mp4",
  "story": {"kicker": "Κεντρική παροχή · Main supply", "gr": "Προστασία<br>από την είσοδο", "en": "Protection from where the water comes in", "cta": ASK,
            "photo": "real_1671.jpg", "pos": "50% 45%"},
  "caption": cap("""🏠 Πριν φτάσει το νερό στις βρύσες σας.

Στην κεντρική παροχή, το προφίλτρο Gross κρατά άμμο, σκουριά και σωματίδια, και ο αποσκληρυντής μειώνει τα άλατα. Μαζί προστατεύουν όλο το σπίτι.

Πραγματικές εγκαταστάσεις μας στην Κύπρο.""",
  """🏠 Before the water reaches your taps.

On the main supply, the Gross pre-filter holds back sand, rust and particles, and the softener cuts limescale. Together they protect the whole house.

Real installations of ours in Cyprus.""", "#αποσκληρυντής #προφίλτρο #κεντρικήπαροχή")},

 {"id": "0117", "date": "Sun 17 Jan", "kind": "post", "title": "Άμμος και σκουριά; Προφίλτρο Gross",
  "post": {"kicker": "Προφίλτρο · Pre-filter", "gr": "Άμμος και<br>σκουριά;", "en": "Sand and rust? A Gross pre-filter on the main supply", "size": 96,
           "body": ("Το ανταλλακτικό φίλτρο του: ερχόμαστε εμείς ή online.", "Its replacement filter: we come to you, or order online."),
           "photo": "real_1671.jpg", "pos": "50% 40%", "hp": 800},
  "story": {"kicker": "Προφίλτρο · Pre-filter", "gr": "Κρατά άμμο<br>και σκουριά", "en": "Holds back sand and rust", "cta": WA,
            "photo": "real_6777.jpg", "pos": "50% 40%"},
  "caption": cap("""🟦 Άμμος και σκουριά στο νερό;

Το προφίλτρο Gross μπαίνει στην κεντρική παροχή και κρατά άμμο, σκουριά και σωματίδια πριν φτάσουν σε βρύσες και συσκευές.

Το ανταλλακτικό φίλτρο του αλλάζει τακτικά: ερχόμαστε εμείς ή το παραγγέλνετε online.""",
  """🟦 Sand and rust in your water?

The Gross pre-filter goes on the main supply and holds back sand, rust and particles before they reach taps and appliances.

Its replacement filter is changed regularly: we come to you, or you order it online.""", "#προφίλτρο #ανταλλακτικόφίλτρο #κεντρικήπαροχή")},

 {"id": "0119", "date": "Tue 19 Jan", "kind": "carousel", "title": "Ποιο ανταλλακτικό φίλτρο έχει το σύστημά μου;",
  "slides": [
    {"cover": True, "kicker": "Ανταλλακτικά · Replacements", "gr": "Ποιο ανταλλακτικό<br>φίλτρο θέλει<br>το σύστημά μου;", "en": "Which replacement filter does my system need?", "size": 74,
     "cta": "Σύρετε · Swipe →", "photo": "real_0241.jpg", "pos": "50% 55%", "hp": 760},
    {"num": "01", "kicker": "RO-101S", "gr": "K5 · K2<br>RO-50S · K7M", "en": "Reverse osmosis under the sink",
     "photo": "real_2310.jpg", "pos": "50% 45%", "ph": 470},
    {"num": "02", "kicker": "ECO Pro", "gr": "Pro 1 · Pro 2<br>Pro HF", "en": "3-stage filter under the sink",
     "photo": "full-image_kitchen-eco_4k_s.jpg", "pos": "68% 72%", "ph": 470},
    {"num": "03", "kicker": "Gross 10\" / 20\"", "gr": "EFG ή B510 / B520", "en": "Pre-filter on the main supply",
     "photo": "real_6777.jpg", "pos": "50% 40%", "ph": 470},
    {"num": "04", "kicker": "Αποσκληρυντής · Softener", "gr": "Ταμπλέτες αλατιού", "en": "Salt tablets, no replacement filter",
     "photo": "real_5551.jpg", "pos": "50% 60%", "ph": 470},
    cta("Δεν είστε σίγουροι;", "Not sure? Send us a photo of your system", body=BOTH)],
  "story": {"kicker": "Ανταλλακτικά · Replacements", "gr": "Στείλτε μας<br>φωτογραφία", "en": "Not sure which one? Send us a photo", "cta": WA,
            "photo": "real_2784.jpg", "pos": "50% 60%"},
  "caption": cap("""🔎 Ποιο ανταλλακτικό φίλτρο θέλει το σύστημά σας;

💧 RO-101S: K5, K2, RO-50S, K7M
💧 ECO Pro: Pro 1, Pro 2, Pro HF
🟦 Gross 10" / 20": EFG ή B510 / B520
🧂 Αποσκληρυντής: ταμπλέτες αλατιού

Δεν είστε σίγουροι; Στείλτε μας μια φωτογραφία στο WhatsApp. Ερχόμαστε εμείς για την αλλαγή, ή το παραγγέλνετε online.""",
  """🔎 Which replacement filter does your system need?

💧 RO-101S: K5, K2, RO-50S, K7M
💧 ECO Pro: Pro 1, Pro 2, Pro HF
🟦 Gross 10" / 20": EFG or B510 / B520
🧂 Softener: salt tablets

Not sure? Send us a photo on WhatsApp. We come to change it, or you order it online.""", "#ανταλλακτικόφίλτρο")},

 {"id": "0121", "date": "Thu 21 Jan", "kind": "reel", "title": "VIDEO · Ο αποσκληρυντής σε σπίτια της Κύπρου", "reel": "r_0121.mp4",
  "story": {"kicker": "Εγκαταστάσεις · Installations", "gr": "Πραγματικές<br>εγκαταστάσεις", "en": "Real installations in Cyprus", "cta": ASK,
            "photo": "real_6014.jpg", "pos": "50% 55%"},
  "caption": cap("""🏡 Στην ταράτσα, στον κήπο, σε ντουλάπι ή στο μηχανοστάσιο.

Ο αποσκληρυντής μπαίνει εκεί που βολεύει το σπίτι σας. Αυτές είναι πραγματικές εγκαταστάσεις μας στην Κύπρο.

Ελάτε να βρούμε μαζί τη σωστή θέση.""",
  """🏡 On the roof, in the garden, in a cabinet or in the plant room.

The softener goes where it suits your home. These are real installations of ours in Cyprus.

Let's find the right spot together.""", "#αποσκληρυντής #εγκατάσταση")},

 {"id": "0123", "date": "Sat 23 Jan", "kind": "post", "title": "ECO Pro: κρατά τα μέταλλα",
  "post": {"kicker": "Πόσιμο νερό · Drinking water", "gr": "ECO Pro:<br>3 στάδια κάτω<br>από τον νεροχύτη", "en": "ECO Pro: 3 stages under the sink", "size": 80,
           "chips": [("Χλώριο", "Chlorine out"), ("Μέταλλα", "Keeps minerals"), ("Δική του βρύση", "Own tap")],
           "photo": "full-image_kitchen-eco_4k_s.jpg", "pos": "66% 60%", "hp": 780},
  "story": {"kicker": "Πόσιμο νερό · Drinking water", "gr": "Κρατά<br>τα μέταλλα", "en": "Filters the water, keeps the minerals", "cta": ASK,
            "photo": "full-image_kitchen-eco_4k_s.jpg", "pos": "68% 60%"},
  "caption": cap("""💧 ECO Pro: φίλτρο 3 σταδίων κάτω από τον νεροχύτη, με δική του βρύση.

Αφαιρεί χλώριο, οργανικές ενώσεις και βαρέα μέταλλα, και κρατά τα μέταλλα του νερού.

Ανταλλακτικά φίλτρα Pro 1, Pro 2 και Pro HF: ερχόμαστε εμείς ή τα παραγγέλνετε online. Για άλατα σε όλο το σπίτι, ρωτήστε μας για αποσκληρυντή.""",
  """💧 ECO Pro: a 3-stage filter under the sink, with its own tap.

It removes chlorine, organic compounds and heavy metals, and keeps the minerals in the water.

Replacement filters Pro 1, Pro 2 and Pro HF: we come to change them, or you order them online. For limescale in the whole house, ask us about a softener.""", "#ECOPro #πόσιμονερό")},

 {"id": "0125", "date": "Mon 25 Jan", "kind": "carousel", "title": "Πώς δουλεύουμε",
  "slides": [
    {"cover": True, "kicker": "Πώς δουλεύουμε · How we work", "gr": "Από την πρώτη<br>ερώτηση ως<br>το σέρβις", "en": "From your first question to the service visit", "size": 76,
     "cta": "Σύρετε · Swipe →", "photo": "real_2217.jpg", "pos": "50% 50%", "hp": 760},
    {"num": "01", "kicker": "Βήμα 1 · Step 1", "gr": "Μας ρωτάτε", "en": "You ask us",
     "body": ("Τηλέφωνο ή WhatsApp: σας λέμε τι ταιριάζει.", "Call or WhatsApp: we tell you what fits.")},
    {"num": "02", "kicker": "Βήμα 2 · Step 2", "gr": "Το εγκαθιστούμε εμείς", "en": "We install it",
     "photo": "real_0005.jpg", "pos": "50% 35%", "ph": 470},
    {"num": "03", "kicker": "Βήμα 3 · Step 3", "gr": "Σας θυμίζουμε", "en": "We remind you when it's time",
     "body": ("Για το ανταλλακτικό φίλτρο ή το σέρβις.", "For the replacement filter or the service.")},
    {"num": "04", "kicker": "Βήμα 4 · Step 4", "gr": "Εμείς ή online", "en": "We come to you, or you order online",
     "photo": "real_0241.jpg", "pos": "50% 55%", "ph": 470},
    cta()],
  "story": {"kicker": "Πώς δουλεύουμε · How we work", "gr": "Σας φροντίζουμε<br>και μετά", "en": "We look after you afterwards too", "cta": WA,
            "photo": "real_2217.jpg", "pos": "50% 50%"},
  "caption": cap("""🤝 Πώς δουλεύουμε:

1⃣ Μας ρωτάτε, και σας λέμε τι ταιριάζει στο σπίτι σας
2⃣ Το εγκαθιστούμε εμείς
3⃣ Σας θυμίζουμε πότε είναι η ώρα για ανταλλακτικό φίλτρο ή σέρβις
4⃣ Ερχόμαστε εμείς, ή το παραγγέλνετε online""",
  """🤝 How we work:

1⃣ You ask us, and we tell you what fits your home
2⃣ We install it
3⃣ We remind you when it's time for a replacement filter or a service
4⃣ We come to you, or you order online""", "#σέρβις #ανταλλακτικόφίλτρο")},

 {"id": "0127", "date": "Wed 27 Jan", "kind": "reel", "title": "VIDEO · Από την εγκατάσταση στο σέρβις", "reel": "r_0127.mp4",
  "story": {"kicker": "Σέρβις · After-sales", "gr": "Μαζί σας<br>και μετά", "en": "With you after the installation", "cta": WA,
            "photo": "real_1408.jpg", "pos": "50% 50%"},
  "caption": cap("""🛠 Από την εγκατάσταση στο σέρβις.

Βρίσκουμε μαζί τη σωστή θέση, το εγκαθιστούμε εμείς, και ερχόμαστε ξανά για σέρβις και ανταλλακτικά φίλτρα. Ή τα παραγγέλνετε online.""",
  """🛠 From installation to service.

Together we find the right spot, we install it, and we come back for service and replacement filters. Or you order them online.""", "#σέρβις #αποσκληρυντής #εγκατάσταση")},

 {"id": "0129", "date": "Fri 29 Jan", "kind": "post", "title": "Πού βλέπετε τα περισσότερα άλατα;",
  "post": {"kicker": "Ερώτηση · Question", "gr": "Πού βλέπετε<br>τα περισσότερα<br>άλατα;", "en": "Where do you see the most limescale at home?", "size": 82,
           "chips": [("Βρύσες", "Taps"), ("Ντους", "Shower"), ("Βραστήρας", "Kettle")],
           "photo": "pro_a800_b.jpg", "pos": "30% 60%", "hp": 780},
  "story": {"kicker": "Ερώτηση · Question", "gr": "Πού βλέπετε<br>άλατα;", "en": "Where do you see limescale? Tell us", "cta": WA,
            "photo": "pro_a800.jpg", "pos": "68% 60%"},
  "caption": cap("""💬 Πού βλέπετε τα περισσότερα άλατα στο σπίτι σας; Στις βρύσες, στο ντους ή στον βραστήρα; Γράψτε μας στα σχόλια.

Ο αποσκληρυντής στην κεντρική παροχή σημαίνει λιγότερα άλατα σε όλο το σπίτι.""",
  """💬 Where do you see the most limescale at home? Taps, shower or kettle? Tell us in the comments.

A softener on the main supply means less limescale in the whole house.""", "#αποσκληρυντής #σκληρόνερό #άλατα")},

 {"id": "0131", "date": "Sun 31 Jan", "kind": "post", "title": "Κλείστε το σέρβις του Φεβρουαρίου",
  "post": {"kicker": "Σέρβις · Service", "gr": "Κλείστε το<br>σέρβις του<br>Φεβρουαρίου", "en": "Book your February service visit", "size": 84,
           "body": BOTH, "photo": "real_2310.jpg", "pos": "50% 45%", "hp": 780},
  "story": {"kicker": "Σέρβις · Service", "gr": "Ραντεβού<br>Φεβρουαρίου", "en": "Book your February visit", "cta": WA,
            "photo": "real_2431.jpg", "pos": "50% 45%"},
  "caption": cap("""📅 Τέλος Ιανουαρίου: κλείστε από τώρα το σέρβις σας για τον Φεβρουάριο.

Ερχόμαστε εμείς για αλλαγή ανταλλακτικού φίλτρου και έλεγχο του συστήματος. Ή παραγγέλνετε το ανταλλακτικό φίλτρο online.""",
  """📅 End of January: book your February service now.

We come to you to change the replacement filter and check the system. Or you order the replacement filter online.""", "#σέρβις #ανταλλακτικόφίλτρο")},
]
