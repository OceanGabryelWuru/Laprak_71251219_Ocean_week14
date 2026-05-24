playstore = {
    "Game": ["Candy Crush", "PUBG", "Among Us", "Instagram", "Free Fire"],
    "Entertainment": ["Netflix", "Spotify", "YouTube", "Instagram"],
    "Lifestyle": ["Instagram", "WhatsApp", "Telegram", "Duolingo"],
    "Social": ["Instagram", "WhatsApp", "Telegram"],
    "Productivity": ["Google Drive", "Microsoft Word", "WhatsApp"],
    "Editorial": ["Adobe Photoshop", "Canva", "Microsoft Word", "capcut"],
    "Education": ["Duolingo", "Google Classroom", "Microsoft Word"]
}

app_count = {}

for kategori, apps in playstore.items():
    for app in apps:
        app_count[app] = app_count.get(app, 0) + 1

print("~Aplikasi yang hanya muncul di satu kategori~ :")
for app, count in app_count.items():
    if count == 1:
        print("-", app)

try:
    n = int(input("\nMasukkan nilai n untuk mencari aplikasi yang muncul di tepat n kategori: "))
    
    print(f"\nAplikasi yang muncul di tepat {n} kategori:")
    found = False
    for app, count in app_count.items():
        if count == n:
            print("-", app)
            found = True
    if not found:
        print("Tidak ada aplikasi yang muncul di tepat", n, "kategori.")

except ValueError:
    print("Input tidak valid! Harus berupa angka.")