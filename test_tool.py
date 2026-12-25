import unittest
from tool import normalize,markdown
class TestTimeline(unittest.TestCase):
    def test_utc_sort(self):
        rows=[{"timestamp":"2026-01-01T10:00:00Z","source":"SOC","event":"triage","reference":"2"},
              {"timestamp":"2026-01-01T15:00:00+05:30","source":"App","event":"alert","reference":"1"}]
        self.assertEqual(normalize(rows)[0]["reference"],"1")
    def test_timezone_required(self):
        with self.assertRaises(ValueError):
            normalize([{"timestamp":"2026-01-01T10:00:00","source":"SOC","event":"x"}])
    def test_escape(self):
        self.assertIn("a&#124;b",markdown(normalize([{"timestamp":"2026-01-01T10:00:00Z","source":"a|b","event":"x"}])))
if __name__=="__main__": unittest.main()
