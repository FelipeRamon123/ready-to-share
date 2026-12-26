import tempfile, unittest, sys, zipfile
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"scripts"))
from export_variants import export
class TestVariants(unittest.TestCase):
    def test_variants_preserve_body_and_policy(self):
        root=Path(__file__).resolve().parents[1]
        with tempfile.TemporaryDirectory() as d:
            dest=Path(d)/"out"; paths=export(root,dest)
            self.assertEqual(len(paths),3)
            expected=(root/"SKILL.md").read_text().split("\n---\n",1)[1]
            for path in paths:
                with zipfile.ZipFile(path) as z:
                    self.assertIsNone(z.testzip())
                    core=z.read("ready-to-share/SKILL.md").decode()
                    self.assertEqual(core.split("\n---\n",1)[1],expected)
                    for readme in ("README.md", "README.pt-BR.md", "README.es.md", "LICENSE"):
                        self.assertEqual(z.read("ready-to-share/"+readme), (root/readme).read_bytes())
                    self.assertIn("ready-to-share/evals/cases.yaml",z.namelist())
                    if "openai-skill" in path.name:
                        self.assertIn("ready-to-share/agents/openai.yaml",z.namelist())
                        self.assertIn(b"allow_implicit_invocation: false",z.read("ready-to-share/agents/openai.yaml"))
                        self.assertEqual(z.read("ready-to-share/agents/openai.yaml"),z.read("ready-to-share/integrations/openai.yaml"))
                    else:
                        self.assertNotIn("ready-to-share/agents/openai.yaml",z.namelist())
                    self.assertEqual("disable-model-invocation: true" in core.split("\n---\n",1)[0], "claude-cursor" in path.name)
            with self.assertRaises(FileExistsError):
                export(root,dest)
if __name__=="__main__":unittest.main()
