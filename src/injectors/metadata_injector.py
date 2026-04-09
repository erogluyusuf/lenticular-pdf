import pikepdf

class MetadataInjector:
    @staticmethod
    def inject(input_path, output_path, ai_instruction):
        try:
            pdf = pikepdf.open(input_path)
            with pdf.open_metadata() as meta:
                meta['dc:description'] = f"LENTICULAR_AI_PROMPT: {ai_instruction}"
            pdf.save(output_path)
            print(f"[+] Başarılı: Metadata enjeksiyonu tamamlandı -> {output_path}")
        except Exception as e:
            print(f"[-] Metadata Enjeksiyon Hatası: {e}")
