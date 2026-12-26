import tempfile, unittest, sys, zipfile
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"scripts"))
from scan_release import scan

class TestScan(unittest.TestCase):
    def test_clean_template(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d); (p/"SKILL.md").write_text("---\nname: demo\ndescription: Demo\n---\nUse a sample.\n")
            self.assertEqual(scan(p)["result"],"no-pattern-matches")
    def test_instance_secret_and_denylist(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d); key="gh"+"p_"+"Q"*30
            (p/"app.json").write_text('{"key":"'+key+'","owner":"Special'+ 'Person"}')
            r=scan(p,"github",("Special"+"Person",))
            self.assertEqual(r["result"],"blocked")
            self.assertNotIn(key,str(r))
            self.assertIn("owner-denylist-in-content",str(r))
    def test_env_and_git_block(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d); (p/".env").write_text("A=1"); (p/".git").mkdir();(p/".git"/"config").write_text("x")
            r=scan(p)
            self.assertEqual(r["result"],"blocked")
            self.assertIn("git-history-in-distributable",str(r))
    def test_safe_env_example(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d); (p/".env.example").write_text('api_key="<YOUR_TOKEN>"')
            self.assertNotEqual(scan(p)["result"],"blocked")
    def test_traversal_zip(self):
        with tempfile.TemporaryDirectory() as d:
            z=Path(d)/"bad.zip"
            with zipfile.ZipFile(z,"w") as f: f.writestr("../escape.txt","unsafe")
            self.assertEqual(scan(z)["result"],"blocked")
            self.assertFalse((Path(d).parent/"escape.txt").exists())
    def test_hidden_history_review(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d); (p/"panel.html").write_text('<script id="cop-'+'history">x</script>')
            self.assertEqual(scan(p)["result"],"review")
    def test_binary_needs_manual_review(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d); (p/"photo.png").write_bytes(b"\x89PNG")
            self.assertEqual(scan(p)["unscanned"],1)
    def test_symlink(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d); (p/"a.txt").write_text("fine"); (p/"link").symlink_to(p/"a.txt")
            self.assertEqual(scan(p)["result"],"blocked")
    def test_private_id_review(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d); (p/"config.json").write_text('{"id":"page_'+'a'*32+'"}')
            self.assertEqual(scan(p)["result"],"review")
if __name__=="__main__": unittest.main()
