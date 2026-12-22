# Pashto Text Normalizer (PLDA-Pashto)

An open-source Python utility developed by the **Pashto Language Digitalization Association (PLDA)** to normalize and clean Pashto Unicode text for AI, LLM, TTS, ASR, and NLP datasets.

د پښتو ژبي د ډیجیټلي کولو ټولني (**PLDA**) له خوا جوړ سوی خلاص Python سکریپټ، چي پښتو متنونه د مصنوعي ځیرکتیا (AI) او ډیټاسیټونو لپاره په معیاري یونیکوډ (UTF-8) اړوي او پاکوي.

---

## Features | ځانګړتیاوي
- Standardizes Arabic/Persian variants (`ك` → `ک`, `ى` → `ی`, `ہ/ە/ة` → `ه`) into standard Pashto Unicode.
- Preserves authentic Pashto characters (`ټ، ډ، ړ، ږ، ښ، ځ، څ، ڼ، ې، ۍ`).
- Removes Tatweel/Kashida (`ـ`), hidden directional marks (LRM/RLM), BOM, and extra whitespace.
- Optional digit normalization (`pashto` ۰-۹ or `western` 0-9) and diacritics removal.

## Quick Usage | د کارولو طریقه

```python
from normalizer import PashtoTextNormalizer

normalizer = PashtoTextNormalizer(normalize_digits="pashto")
dirty_text = "دا  د  پښتو  ژبي  ــــ  ډیجیټلي  كولو  ټولنه  ده  ٢٠٢٦"
clean_text = normalizer.normalize(dirty_text)
print(clean_text)
```

## Author & Attribution | لیکونکی او سرچینه
- **Author:** Safiullah Mohammadi (Technical Affairs Manager, PLDA)
- **Organization:** Pashto Language Digitalization Association (PLDA), Kandahar, Afghanistan
- **Website:** https://plda.online
- **Hugging Face:** https://huggingface.co/PLDA-Pashto
- **License:** MIT License
