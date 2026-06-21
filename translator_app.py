from deep_translator import GoogleTranslator

text = input("Enter text: ")
source = input("Enter source language code (en, hi, te): ")
target = input("Enter target language code (en, hi, te): ")

translated = GoogleTranslator(
    source=source,
    target=target
).translate(text)

print("\nTranslated Text:")
print(translated)