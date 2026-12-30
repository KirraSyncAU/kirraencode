import pathlib, sys, unittest
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
import app

class TestHelpAbout(unittest.TestCase):
    def test_help_about_standard(self):
        for needle in ("❓ Help", "⭐ About KirraEncode", app.VERSION, "Copy system info",
                       "Rasel Mahmud", "Ashi and Arizrah", "KirraSyncAU@gmail.com",
                       "github.com/KirraSyncAU/kirraencode/releases",
                       "github.com/KirraSyncAU/kirraencode/issues", 'href="#about"'):
            self.assertIn(needle, app.PAGE)
if __name__ == "__main__":
    unittest.main()
