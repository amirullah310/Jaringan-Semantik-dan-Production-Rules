# Jaringan Semantik Versi Simpel
jaringan = {
    "Tweety": [("IS-A", "Canary")],
    "Canary": [("IS-A", "Bird")],
    "Penguin": [("IS-A", "Bird"), ("TRAVEL", "Walk")],
    "Bird": [("IS-A", "Animal"), ("HAS", "Wings"), ("TRAVEL", "Fly")],
    "Animal": [("BREATHE", "Air")]
}

def tampilkan_info(node):
    print(f"\nInformasi {node}:")
    # Menggunakan .get() agar tidak error jika node tidak ada
    for relasi, objek in jaringan.get(node, []):
        print(f"  {node} {relasi} {objek}")

if __name__ == "__main__":
    # Langsung loop daftar node yang ingin dicari
    for item in ["Bird", "Canary", "Penguin", "Tweety", "Animal"]:
        tampilkan_info(item)
