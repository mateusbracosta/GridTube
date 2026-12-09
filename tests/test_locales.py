import re
import unittest
from pathlib import Path

import app

STATIC = Path(app.__file__).resolve().parent / "static"
ADDED = ("es", "de", "fr", "it", "ru", "ja", "ko", "zh-CN")
ENTRY = re.compile(r'^  ([A-Za-z_][A-Za-z0-9_]*): (\[|")', re.M)
STRING = re.compile(r'"((?:[^"\\]|\\.)*)"')


def english_strings():
    source = (STATIC / "app.js").read_text(encoding="utf-8")
    table = source[:source.index("\n};\n")]
    strings = {}
    for line in table.splitlines():
        match = re.match(r'^  ([A-Za-z_][A-Za-z0-9_]*): \[(.*)\],?$', line)
        if match:
            strings[match[1]] = STRING.findall(match[2])[1]
    return strings


def locale_strings(code):
    text = (STATIC / "locales" / f"{code}.js").read_text(encoding="utf-8")
    strings = {}
    for line in text.splitlines():
        match = re.match(r'^  ([A-Za-z_][A-Za-z0-9_]*): "((?:[^"\\]|\\.)*)",$', line)
        if match:
            if match[1] in strings:
                raise AssertionError(f"{code}: duplicate key {match[1]}")
            strings[match[1]] = match[2]
    return strings


class LocaleTests(unittest.TestCase):
    def test_every_added_language_translates_every_interface_string(self):
        english = english_strings()
        self.assertGreater(len(english), 400)
        for code in ADDED:
            with self.subTest(locale=code):
                strings = locale_strings(code)
                self.assertEqual(sorted(set(english) - set(strings)), [], "missing")
                self.assertEqual(sorted(set(strings) - set(english)), [], "unknown")
                for key, value in strings.items():
                    self.assertTrue(value.strip(), key)
                    self.assertEqual(sorted(re.findall(r"\{\w+\}", value)),
                                     sorted(re.findall(r"\{\w+\}", english[key])), key)

    def test_language_selector_lists_every_locale_file(self):
        source = (STATIC / "app.js").read_text(encoding="utf-8")
        listed = re.findall(r'\["([a-zA-Z-]+)","[^"]+"\]', source[source.index("const LOCALES"):source.index("function supportedLocale")])
        self.assertEqual(listed, ["pt-BR", "en", *("es", "de", "fr", "it", "ru", "ja", "ko", "zh-CN")])
        self.assertEqual(sorted(path.stem for path in (STATIC / "locales").glob("*.js")), sorted(ADDED))
