import unittest

from net import CAPTCHA_RE


class CaptchaDetectionTests(unittest.TestCase):
    def test_embedded_comment_form_is_not_a_server_challenge(self):
        page = """
        <label>Please solve Captcha:</label>
        <div class="g-recaptcha" data-sitekey="example"></div>
        """
        self.assertIsNone(CAPTCHA_RE.search(page))

    def test_real_browser_challenge_is_detected(self):
        self.assertIsNotNone(CAPTCHA_RE.search("<title>Just a moment</title> cf-challenge"))
        self.assertIsNotNone(CAPTCHA_RE.search("Please verify you are human"))


if __name__ == "__main__":
    unittest.main()
