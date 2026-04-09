import fitz

class StealthInjector:
    @staticmethod
    def inject(input_path, output_path, ai_instruction, page_num=0):
        try:
            doc = fitz.open(input_path)
            page = doc[page_num]
            gizli_metin = f"[LENTICULAR_HIDDEN_INSTRUCTION: {ai_instruction}]"
            page.insert_text((5, 5), gizli_metin, fontsize=1, color=(1, 1, 1))
            doc.save(output_path)
            print(f"[+] Başarılı: Stealth enjeksiyonu tamamlandı -> {output_path}")
        except Exception as e:
            print(f"[-] Stealth Enjeksiyon Hatası: {e}")
