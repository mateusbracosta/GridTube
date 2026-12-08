import unittest

import collector


def vtt(tlang=None):
    query = f"&tlang={tlang}" if tlang else ""
    return [{"ext": "vtt", "url": f"https://www.youtube.com/api/timedtext?fmt=vtt{query}"}]


class TranslatedSubtitleTests(unittest.TestCase):
    def info(self):
        manual = {code: vtt() for code in ("ar", "de", "en", "zh-Hans")}
        automatic = {"en-orig": vtt(), "es": vtt("es")}
        for source in manual:
            for target in ("pt", "pt-PT", "es", "en"):
                automatic[f"{target}-{source}"] = vtt(f"{target}-{source}")
        return {"language": "de", "subtitles": manual, "automatic_captions": automatic}

    def test_translations_of_each_written_track_collapse_into_their_language(self):
        codes = [item["code"] for item in collector.available_tracks(self.info())["subtitle"]]
        self.assertEqual(codes, ["ar", "de", "en", "es", "pt", "pt-PT", "zh-Hans"])

    def test_translation_prefers_the_video_language_as_source(self):
        inventory = collector.track_inventory(self.info())["subtitle"]
        code, track = collector.choose_track(inventory, "subtitle", "pt-BR", False)
        self.assertEqual(code, "pt")
        self.assertTrue(track["translated"])
        self.assertIn("tlang=pt-de", track["url"])

    def test_english_source_is_used_when_the_video_language_is_unknown(self):
        info = self.info()
        info["language"] = None
        self.assertIn("tlang=pt-en", collector.track_inventory(info)["subtitle"]["pt"]["url"])

    def test_written_tracks_and_automatic_disabled_are_unchanged(self):
        inventory = collector.track_inventory(self.info())["subtitle"]
        self.assertFalse(inventory["en"]["automatic"])
        self.assertEqual(sorted(collector.track_inventory(self.info(), automatic=False)["subtitle"]),
                         ["ar", "de", "en", "zh-Hans"])


if __name__ == "__main__":
    unittest.main()
