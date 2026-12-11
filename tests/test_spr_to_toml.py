"""Tests for the sprtool toml subcommand — python3 -m unittest discover -s tests"""

import hashlib
import os
import subprocess
import sys
import tempfile
import tomllib
import unittest

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, REPO)

import sprtool

VALID = """Preamble context line.
- First statement asserts a core concept.
- Second statement carries an association.
Interstitial prose.
- Third statement completes the priming set.
"""

# Red Witness: quotes, backslashes, tabs and other control characters,
# unicode. A broken escaper makes tomllib reject or alter the text.
NASTY = 'He said "hi" and C:\\path\\new \ttab \x01 caf\u00e9 \u2603 end'
NASTY_DOC = """- Plain opening statement here.
- Plain second statement here.
- %s
""" % NASTY


def run(*args):
    return subprocess.run(
        [sys.executable] + list(args), capture_output=True, text=True, encoding="utf-8", cwd=REPO,
        env=dict(os.environ, PYTHONIOENCODING="utf-8")
    )


class TestToml(unittest.TestCase):
    def _write(self, text):
        handle = tempfile.NamedTemporaryFile("w", suffix=".md", delete=False, encoding="utf-8")
        handle.write(text)
        handle.close()
        self.addCleanup(os.unlink, handle.name)
        return handle.name

    def test_round_trip_equals_parsed_document(self):
        path = self._write(VALID)
        result = run("sprtool.py", "toml", path)
        self.assertEqual(result.returncode, 0, result.stderr)
        data = tomllib.loads(result.stdout)
        doc = sprtool.parse(VALID)
        self.assertEqual(
            [(s["line"], s["text"]) for s in data["statement"]], doc["statements"]
        )
        self.assertEqual([s["index"] for s in data["statement"]], [1, 2, 3])
        self.assertEqual(
            [(c["line"], c["text"]) for c in data["context"]], doc["context"]
        )
        spr = data["spr"]
        self.assertEqual(spr["statement_count"], 3)
        self.assertEqual(spr["schema_version"], 1)
        self.assertEqual(spr["source"], path)
        with open(path, "rb") as handle:
            self.assertEqual(spr["source_sha512"], hashlib.sha512(handle.read()).hexdigest())

    def test_byte_identical_rerun(self):
        path = self._write(VALID)
        first = run("sprtool.py", "toml", path)
        second = run("spr_to_toml.py", path)
        self.assertEqual(first.returncode, 0)
        self.assertEqual(second.returncode, 0)
        self.assertEqual(first.stdout, second.stdout)
        self.assertEqual(first.stdout, run("sprtool.py", "toml", path).stdout)

    def test_violations_refused(self):
        path = self._write("- Only one statement here.\n- Only one statement here.\n")
        result = run("sprtool.py", "toml", path)
        self.assertEqual(result.returncode, 1)
        self.assertEqual(result.stdout, "")
        self.assertIn("S1", result.stderr)
        self.assertIn("S4", result.stderr)

    def test_missing_file_refused(self):
        result = run("spr_to_toml.py", os.path.join(REPO, "no-such-file.md"))
        self.assertEqual(result.returncode, 1)
        self.assertEqual(result.stdout, "")

    def test_red_witness_escapes_survive_round_trip_via_cli(self):
        path = self._write(NASTY_DOC)
        result = run("sprtool.py", "toml", path)
        self.assertEqual(result.returncode, 0, result.stderr)
        data = tomllib.loads(result.stdout)
        self.assertEqual(data["statement"][2]["text"], NASTY)

    def test_red_witness_newlines_in_text(self):
        # parse() never yields newlines, but to_toml must still be safe.
        text = 'line one "q"\nline two \\ back\r\nend'
        doc = {"statements": [(1, text)], "context": [(2, text)]}
        data = tomllib.loads(sprtool.to_toml(doc, 'src "x"\\.md', b"abc"))
        self.assertEqual(data["statement"][0]["text"], text)
        self.assertEqual(data["context"][0]["text"], text)
        self.assertEqual(data["spr"]["source"], 'src "x"\\.md')

    def test_corpus_emits_parseable_toml(self):
        for rel in ("examples/SPR.md", "examples/HMCS.md"):
            result = run("sprtool.py", "toml", os.path.join(REPO, rel))
            self.assertEqual(result.returncode, 0, result.stderr)
            data = tomllib.loads(result.stdout)
            self.assertEqual(data["spr"]["statement_count"], len(data["statement"]))


if __name__ == "__main__":
    unittest.main()
