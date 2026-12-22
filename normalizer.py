"""
Pashto Text Normalizer (PLDA-Pashto)
------------------------------------
Open-source Python utility to normalize and clean Pashto Unicode text
for AI, LLM, TTS, and NLP datasets.

Author: Safiullah Mohammadi (Technical Affairs Manager, PLDA)
Organization: Pashto Language Digitalization Association (PLDA)
Website: https://plda.online
License: MIT
"""

import re
import unicodedata


class PashtoTextNormalizer:
    """Standardizes Pashto Unicode text while preserving authentic Pashto letters."""

    # Character mappings to standard Pashto Unicode
    CHAR_MAP = {
        "\u0643": "\u06a9",  # Arabic Kaf (ك) -> Pashto/Persian Kaf (ک)
        "\u0649": "\u06cc",  # Alef Maksura (ى) -> Standard Ye (ی)
        "\u06c0": "\u0647\u0654",  # Heh with Yeh above (ۀ) -> normalized form
        "\u06c1": "\u0647",  # Urdu Heh Goal (ہ) -> Standard Heh (ه)
        "\u06d5": "\u0647",  # Ae (ە) -> Standard Heh (ه)
        "\u0629": "\u0647",  # Teh Marbuta (ة) -> Standard Heh (ه)
        "\u0640": "",        # Remove Tatweel / Kashida (ـ)
        "\u200e": "",        # Remove Left-to-Right Mark (LRM)
        "\u200f": "",        # Remove Right-to-Left Mark (RLM)
        "\ufeff": "",        # Remove Byte Order Mark (BOM)
    }

    # Arabic-Indic & Extended Arabic-Indic digits to Western or Pashto digits
    ARABIC_DIGITS = str.maketrans("٠١٢٣٤٥٦٧٨٩", "۰۱۲۳۴۵۶۷۸۹")
    WESTERN_DIGITS = str.maketrans("۰۱۲۳۴۵۶۷۸۹٠١٢٣٤٥٦٧٨٩", "01234567890123456789")

    def __init__(self, normalize_digits: str = "pashto", remove_diacritics: bool = False):
        """
        Args:
            normalize_digits: "pashto" (۰-۹), "western" (0-9), or "none".
            remove_diacritics: If True, strips Arabic harakat (zabar, zer, pesh).
        """
        self.normalize_digits = normalize_digits
        self.remove_diacritics = remove_diacritics
        self._char_table = str.maketrans(self.CHAR_MAP)
        self._diacritics_re = re.compile(r"[\u064B-\u0652\u0670]")
        self._multi_space_re = re.compile(r"[ \t]+")
        self._multi_newline_re = re.compile(r"\n{3,}")

    def normalize(self, text: str) -> str:
        if not text:
            return ""

        # 1. Unicode NFC normalization
        text = unicodedata.normalize("NFC", text)

        # 2. Apply character standardization
        text = text.translate(self._char_table)

        # 3. Optional diacritic removal
        if self.remove_diacritics:
            text = self._diacritics_re.sub("", text)

        # 4. Normalize digits
        if self.normalize_digits == "pashto":
            text = text.translate(self.ARABIC_DIGITS)
        elif self.normalize_digits == "western":
            text = text.translate(self.WESTERN_DIGITS)

        # 5. Clean up extra spaces and blank lines
        text = self._multi_space_re.sub(" ", text)
        text = self._multi_newline_re.sub("\n\n", text)
        lines = [line.strip() for line in text.splitlines()]
        return "\n".join(lines).strip()


if __name__ == "__main__":
    sample = "دا  د  پښتو  ژبي  ــــ  ډیجیټلي  كولو  ټولنه  ده  ٢٠٢٦"
    normalizer = PashtoTextNormalizer(normalize_digits="pashto")
    print("Original:  ", sample)
    print("Normalized:", normalizer.normalize(sample))
