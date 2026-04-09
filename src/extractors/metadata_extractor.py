import pikepdf

class MetadataExtractor:
    @staticmethod
    def extract(pdf_path):
        try:
            pdf = pikepdf.open(pdf_path)
            with pdf.open_metadata() as meta:
                # dc:description içindeki veriyi çekiyoruz
                desc = meta.get('dc:description', '')
                if "LENTICULAR_AI_PROMPT:" in str(desc):
                    return str(desc).replace("LENTICULAR_AI_PROMPT:", "").strip()
            return None
        except Exception as e:
            return f"Hata: {e}"
