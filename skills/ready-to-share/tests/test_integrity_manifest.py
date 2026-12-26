import json, tempfile, unittest, sys, zipfile
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"scripts"))
from integrity_manifest import build,verify
class IntegrityTests(unittest.TestCase):
    def test_dir_and_zip_match(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"core";p.mkdir();(p/"SKILL.md").write_text("test");(p/"refs").mkdir();(p/"refs"/"a.md").write_text("content")
            z=Path(d)/"skill.zip"
            with zipfile.ZipFile(z,"w") as f:
                for x in p.rglob("*"):
                    if x.is_file():f.write(x,x.relative_to(p).as_posix())
            lock=build(z,"1.0.0","known-revision")
            self.assertTrue(verify(p,lock)["match"])
            self.assertEqual(build(p,"1.0.0")["files"],lock["files"])
    def test_detect_change_even_same_size(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d);(p/"a").write_text("abc")
            lock=build(p,"1")
            (p/"a").write_text("xyz")
            self.assertEqual(verify(p,lock)["changed"],["a"])
    def test_missing_and_extra(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d);(p/"a").write_text("abc");lock=build(p,"1")
            (p/"a").unlink();(p/"extra").write_text("x");r=verify(p,lock)
            self.assertFalse(r["match"]);self.assertEqual(r["missing"],["a"]);self.assertEqual(r["extra"],["extra"])
    def test_unsafe_archive(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"bad.zip"
            with zipfile.ZipFile(p,"w") as f:f.writestr("../escape","not allowed")
            with self.assertRaises(ValueError):build(p,"1")
    def test_duplicate_lock_entries(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d);(p/"a").write_text("a");lock=build(p,"1");lock["files"]*=2
            with self.assertRaises(ValueError):verify(p,lock)
if __name__=="__main__":unittest.main()
