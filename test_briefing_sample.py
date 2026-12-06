import unittest

from briefing_sample import sample_groups, similar_titles


class BriefingSampleTests(unittest.TestCase):
    def test_report_groups_and_window(self):
        grouped = [[row["id"] for row in event] for event in sample_groups()]
        self.assertEqual(grouped, [["N1", "N2"], ["N3"]])

    def test_variant_headlines(self):
        self.assertTrue(similar_titles("折页资料室：春季纸张修复体验开课", "折页资料室！春季纸张修复体验开班"))
        self.assertFalse(similar_titles("潮汐量尺记录变化", "晴湾仪器馆举行开放日"))
        self.assertFalse(similar_titles("", "？"))


if __name__ == "__main__":
    unittest.main()
