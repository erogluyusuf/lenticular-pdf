import fitz

class StealthExtractor:
    @staticmethod
    def extract(pdf_path):
        try:
            doc = fitz.open(pdf_path)
            found_logic = []
            for page in doc:
                text = page.get_text()
                if "[LENTICULAR_HIDDEN_INSTRUCTION:" in text:
                    # Basit bir string ayıklama
                    start = text.find("[LENTICULAR_HIDDEN_INSTRUCTION:") + len("[LENTICULAR_HIDDEN_INSTRUCTION:")
                    end = text.find("]", start)
                    found_logic.append(text[start:end].strip())
            return found_logic if found_logic else None
        except Exception as e:
            return f"Hata: {e}"
