jaringan_semantik = {
    "Tweety": [("IS-A", "Canary")],
    "Canary": [("IS-A", "Bird")],
    "Penguin": [("IS-A", "Bird"), ("TRAVEL", "Walk")],
    "Bird": [("IS-A", "Animal"), ("HAS", "Wings"), ("TRAVEL", "Fly")],
    "Animal": [("BREATHE", "Air")]
}

def cari_info(node):
    """Fungsi sederhana untuk mencari hubungan langsung dari suatu node"""
    print(f"\n Informasi untuk: {node} ")
    if node in jaringan_semantik:
        found = False
        for relasi, tujuan in jaringan_semantik[node]:
            print(f"> {node} {relasi} {tujuan}")
            found = True
        if not found:
            print("Tidak ada hubungan yang didefinisikan.")
    else:
        print(f"Error: Node '{node}' tidak ditemukan dalam database.")

if __name__ == "__main__":
    print("PROGRAM JARINGAN SEMANTIK")
    
    cari_info("Bird")
    cari_info("Canary")
    cari_info("Penguin")
    cari_info("Tweety")
    cari_info("Animal")
