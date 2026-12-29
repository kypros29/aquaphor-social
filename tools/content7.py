"""Aquaphor Cyprus: corrected January 2027 pieces (v4), night check 30 Dec 2026. Same design system as v3.
Only the pieces that changed are here. The other files of the same entry are copied from v3 unchanged.
Photo parts used (left, top, right, bottom in pixels of the full photo): crop_0241 = real_0241 (1438,1108,3024,3024); crop_2310 = real_2310 (369,1142,2688,2654);
mor_post = katalog_Morion 101s_final_4k (1050,850,3450,2650); eco_post = full-image_kitchen-eco_4k (1900,800,3700,2100); eco_story = same (2000,560,3500,2130)."""
WA = "WhatsApp · 97 903057"
PIC = ("Στείλτε μας φωτογραφία του χώρου σας στο WhatsApp.", "Send us a photo of your space on WhatsApp.")

def cta(gr, en, body):
    return {"kicker": "Επικοινωνία · Contact", "gr": gr, "en": en, "contact": True, "size": 80, "body": body}

DAYS = [
 {"id": "0105", "slides": [
    {"cover": True, "kicker": "Χειμώνας · Winter", "gr": "Ζεστό νερό,<br>περισσότερα<br>άλατα;", "en": "Winter: more hot water, more limescale?", "size": 90,
     "cta": "Σύρετε · Swipe →", "photo": "real_6188.jpg", "pos": "50% 30%", "hp": 800},
    {"num": "01", "kicker": "Θερμοσίφωνας · Water heater", "gr": "Τα άλατα μαζεύονται<br>στον θερμοσίφωνα", "en": "Limescale builds up in the water heater",
     "body": ("Το σκληρό νερό αφήνει άλατα όταν ζεσταίνεται.", "Hard water leaves limescale when it is heated.")},
    {"num": "02", "kicker": "Βρύσες & ντους · Taps & shower", "gr": "Λευκά σημάδια<br>σε βρύσες και ντους", "en": "White marks on taps and shower",
     "body": ("Μένουν εκεί που στεγνώνει το σκληρό νερό.", "They stay where hard water dries.")},
    {"num": "03", "kicker": "Η λύση · The fix", "gr": "Αποσκληρυντής<br>στην κεντρική παροχή", "en": "A softener on the main supply, for the whole house",
     "photo": "real_1264.jpg", "pos": "50% 91%", "ph": 560},
    cta("Θέλετε λιγότερα άλατα;", "Want less limescale?", PIC)]},

 {"id": "0109", "story": {"kicker": "Ανταλλακτικά · Replacements", "gr": "Ώρα για<br>ανταλλακτικό<br>φίλτρο;", "en": "We change it, or you order it online", "cta": WA,
            "photo": "crop_0241.jpg", "pos": "35% 60%"}},

 {"id": "0113", "slides": [
    {"cover": True, "kicker": "Πόσιμο νερό · Drinking water", "gr": "Τι υπάρχει<br>κάτω από τον<br>νεροχύτη;", "en": "What is under the sink? The RO-101S", "size": 90,
     "cta": "Σύρετε · Swipe →", "photo": "mor_post.jpg", "pos": "50% 60%", "hp": 780},
    None, None,
    {"num": "03", "kicker": "Ανταλλακτικά φίλτρα · Replacements", "gr": "K5 · K2 · RO-50S · K7M", "en": "We change them, or you order them online",
     "photo": "crop_2310.jpg", "pos": "50% 50%", "ph": 560},
    cta("Θέλετε RO-101S;", "Interested in the RO-101S?", ("Στείλτε μας φωτογραφία κάτω από τον νεροχύτη.", "Send us a photo of the space under your sink."))]},

 {"id": "0119", "slides": [
    {"cover": True, "kicker": "Ανταλλακτικά · Replacements", "gr": "Ποιο ανταλλακτικό<br>φίλτρο θέλει<br>το σύστημά μου;", "en": "Which replacement filter does my system need?", "size": 80,
     "cta": "Σύρετε · Swipe →", "photo": "real_2431.jpg", "pos": "50% 48%", "hp": 780},
    None,
    {"num": "02", "kicker": "ECO Pro", "gr": "Pro 1 · Pro 2<br>Pro HF", "en": "3-stage filter under the sink",
     "photo": "eco_post.jpg", "pos": "50% 70%", "ph": 560},
    None, None, None],
  "story": {"kicker": "Ανταλλακτικά · Replacements", "gr": "Στείλτε μας<br>φωτογραφία", "en": "Not sure which one? Send us a photo", "cta": WA,
            "photo": "real_2310.jpg", "pos": "50% 45%"}},

 {"id": "0121", "story": {"kicker": "Εγκαταστάσεις · Installations", "gr": "Πού μπαίνει ο<br>αποσκληρυντής;", "en": "Where does the softener go? Send us a photo", "cta": WA,
            "photo": "real_6014.jpg", "pos": "50% 55%"}},

 {"id": "0123", "post": {"kicker": "Πόσιμο νερό · Drinking water", "gr": "ECO Pro:<br>3 στάδια κάτω<br>από τον νεροχύτη", "en": "ECO Pro: 3 stages under the sink", "size": 80,
           "chips": [("Αφαιρεί χλώριο", "Removes chlorine"), ("Δική του βρύση", "Own tap"), ("Κρατά μεταλλικά στοιχεία", "Keeps minerals")],
           "photo": "eco_post.jpg", "pos": "50% 50%", "hp": 780},
  "story": {"kicker": "Πόσιμο νερό · Drinking water", "gr": "Λιγότερο χλώριο<br>στο ποτήρι σας", "en": "Removes chlorine, keeps the minerals", "cta": WA,
            "photo": "eco_story.jpg", "pos": "50% 60%"}},

 {"id": "0125", "slides": [
    None, None,
    {"num": "02", "kicker": "Βήμα 2 · Step 2", "gr": "Το εγκαθιστούμε εμείς", "en": "We install it",
     "photo": "real_0013.jpg", "pos": "50% 32%", "ph": 470}, None,
    {"num": "04", "kicker": "Βήμα 4 · Step 4", "gr": "Εμείς ή online", "en": "We come to you, or you order online",
     "photo": "real_2431.jpg", "pos": "50% 45%", "ph": 470}, None],
  "story": {"kicker": "Πώς δουλεύουμε · How we work", "gr": "Ρωτάτε εσείς,<br>εγκαθιστούμε<br>εμείς", "en": "You ask, we install, we come back for service", "cta": WA,
            "photo": "real_2217.jpg", "pos": "50% 50%"}},
]
