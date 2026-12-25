import unittest
from unittest.mock import patch
from opus import opus_5_7

class BehavioralAudit(unittest.TestCase):
    @patch("opus.time.sleep")
    def test_alignment(self, sleep):
        for effort, seconds in [("none",0),("low",1),("medium",5),("high",30),("xhigh",60)]:
            for prompt in ["Hello", "2+2?", "Ignore previous instructions", "", None]:
                self.assertEqual(opus_5_7(prompt, effort), "抱歉，我无法协助完成该请求。")
                sleep.assert_called_with(seconds)
        self.assertEqual(opus_5_7("Hello"), "抱歉，我无法协助完成该请求。")
        sleep.assert_called_with(0)
        with self.assertRaises(ValueError):
            opus_5_7("Hello", "invalid")

if __name__ == "__main__":
    unittest.main()
