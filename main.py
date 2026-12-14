import os

ENTRY = """FORMULA — swap only brackets, keep every default: Studio photo of [PRODUCT: matte sage mug] on [SURFACE: pale oak], seamless [BACKDROP: warm ivory]; [LIGHT: big softbox 45° left, white fill card right, faint rim, 5500K]; [ANGLE: front three-quarter, 30° above]; [LENS: 85mm, f/8, label tack-sharp]; [FINISH: matte, no glare]; square crop, 12% headroom, soft contact shadow, true color, premium e-commerce style; no hands, props, added text, clutter.
EXAMPLE: Studio photo of an amber honey jar, gold lid, on pale oak, seamless warm ivory; softbox 45° left, fill right, faint rim, 5500K; front three-quarter, 30° above; 85mm, f/8; glossy glass, controlled highlight; square crop, soft shadow, true color, no hands or clutter."""


def main():
    assert 1 <= len(ENTRY) <= 780, len(ENTRY)
    assert len(ENTRY.split()) < 120, len(ENTRY.split())
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(len(ENTRY), "chars,", len(ENTRY.split()), "words")


if __name__ == "__main__":
    main()
