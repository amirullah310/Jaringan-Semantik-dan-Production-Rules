def jalankan_sistem_produksi():
    print("SISTEM PRODUKSI (PRODUCTION RULES)")
    
    gejala = ["sakit kepala", "pusing", "kedinginan", "demam"]
    
    print(f"Gejala yang dirasakan: {', '.join(gejala)}")

    if "sakit kepala" in gejala and "pusing" in gejala and "kedinginan" in gejala and "demam" in gejala:
        print("IF [Sakit kepala AND Pusing AND Kedinginan AND Demam]")
        print("THEN [Meriang]")
        print("\nHasil: Pasien didiagnosa MERIANG.")
    
    elif "sakit perut" in gejala and "mules" in gejala:
        print("IF [Sakit perut AND Mules]")
        print("THEN [Diare]")
        print("\nHasil: Pasien didiagnosa DIARE.")

    elif "bersin" in gejala and "batuk" in gejala and "pilek" in gejala:
        print("IF [Bersin AND Batuk AND Pilek]")
        print("THEN [Flu / Batuk Pilek]")
        print("\nHasil: Pasien didiagnosa FLU.")

    elif "lemas" in gejala and "pegal-pegal" in gejala:
        print("IF [Lemas AND Pegal-pegal]")
        print("THEN [Kelelahan]")
        print("\nHasil: Pasien didiagnosa KELELAHAN.")
    
    else:
        print("Hasil: Tidak ada aturan yang cocok dengan gejala.")

if __name__ == "__main__":
    jalankan_sistem_produksi()