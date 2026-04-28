def jalankan_sistem_produksi():
    print("SISTEM PRODUKSI (PRODUCTION RULES)")
    
    gejala = ["sakit kepala", "pusing", "kedinginan", "demam"]
    
    print(f"Gejala yang dirasakan: {', '.join(gejala)}\n")

    if "sakit kepala" in gejala and "pusing" in gejala and "kedinginan" in gejala and "demam" in gejala:
        print("Aturan yang terpenuhi:")
        print("IF [Sakit kepala AND Pusing AND Kedinginan AND Demam]")
        print("THEN [Meriang]")
        inferensi = "Pasien didiagnosa MERIANG"
        print(f"Inferensi: {inferensi}")
    
    elif "sakit perut" in gejala and "mules" in gejala:
        print("Aturan yang terpenuhi:")
        print("IF [Sakit perut AND Mules]")
        print("THEN [Diare]")
        inferensi = "Pasien didiagnosa DIARE"
        print(f"Inferensi : {inferensi}")

    elif "bersin" in gejala and "batuk" in gejala and "pilek" in gejala:
        print("Aturan yang terpenuhi:")
        print("IF [Bersin AND Batuk AND Pilek]")
        print("THEN [Flu / Batuk Pilek]")
        inferensi = "Pasien didiagnosa FLU"
        print(f"Inferensi : {inferensi}")

    elif "lemas" in gejala and "pegal-pegal" in gejala:
        print("Aturan yang terpenuhi:")
        print("IF [Lemas AND Pegal-pegal]")
        print("THEN [Kelelahan]")
        inferensi = "Pasien didiagnosa KELELAHAN"
        print(f"Inferensi : {inferensi}")
    
    else:
        inferensi = "Tidak terdiagnosa"
        print(f"Inferensi : {inferensi} (Tidak ada aturan yang cocok dengan gejala)")

if __name__ == "__main__":
    jalankan_sistem_produksi()