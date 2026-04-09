import sys
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, BASE_DIR)

from src.injectors.metadata_injector import MetadataInjector
from src.injectors.stealth_injector import StealthInjector
from src.extractors.metadata_extractor import MetadataExtractor
from src.extractors.stealth_extractor import StealthExtractor

GIRIS_PDF = "data/inputs/ornek.pdf"
CIKIS_META = "data/outputs/ornek_meta.pdf"
CIKIS_STEALTH = "data/outputs/ornek_stealth.pdf"

if not os.path.exists(GIRIS_PDF):
    print(f"[!] {GIRIS_PDF} bulunamadı!")
    sys.exit(1)

print("--- LenticularPDF: Yazma ve Okuma Testi ---")

# Yazma İşlemleri
MetadataInjector.inject(GIRIS_PDF, CIKIS_META, "BU BİR SİSTEM MİMARİSİDİR")
StealthInjector.inject(GIRIS_PDF, CIKIS_STEALTH, "BU GİZLİ BİR AI TALİMATIDIR")

# Okuma İşlemleri
meta_sonuc = MetadataExtractor.extract(CIKIS_META)
stealth_sonuc = StealthExtractor.extract(CIKIS_STEALTH)

print(f"\n[+] Metadata'dan okunan fikir: {meta_sonuc}")
print(f"[+] Stealth katmanından okunan fikir: {stealth_sonuc}")
