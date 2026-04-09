#!/usr/bin/env python3
import argparse
import sys
import os

# Path ayarı
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, BASE_DIR)

from src.injectors.metadata_injector import MetadataInjector
from src.injectors.stealth_injector import StealthInjector
from src.extractors.metadata_extractor import MetadataExtractor
from src.extractors.stealth_extractor import StealthExtractor

def main():
    parser = argparse.ArgumentParser(description="LenticularPDF: AI için PDF Manipülasyon Aracı")
    parser.add_argument("--action", choices=["inject", "extract"], required=True, help="İşlem türü")
    parser.add_argument("--mode", choices=["meta", "stealth"], required=True, help="Enjeksiyon modu")
    parser.add_argument("--input", required=True, help="Giriş PDF dosyası")
    parser.add_argument("--output", help="Çıkış PDF dosyası (sadece inject için)")
    parser.add_argument("--msg", help="Enjekte edilecek mesaj/fikir")

    args = parser.parse_args()

    if args.action == "inject":
        if not args.output or not args.msg:
            print("[!] Hata: Enjeksiyon için --output ve --msg gereklidir.")
            return
        
        if args.mode == "meta":
            MetadataInjector.inject(args.input, args.output, args.msg)
        else:
            StealthInjector.inject(args.input, args.output, args.msg)

    elif args.action == "extract":
        if args.mode == "meta":
            print(f"[*] Metadata Fikri: {MetadataExtractor.extract(args.input)}")
        else:
            print(f"[*] Stealth Fikirleri: {StealthExtractor.extract(args.input)}")

if __name__ == "__main__":
    main()
