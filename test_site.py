"""Kiem tra tu dong cho app ChamDiem-NETCO. Chi doc file, khong ket noi database."""
import re
import subprocess
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PAGES = ["index.html", "tong-hop.html"]
SCRIPTS = ["auth.js", "supabase-client.js", "supabase-config.js"]


def doc(name):
    return (ROOT / name).read_text(encoding="utf-8")


def node_check(path):
    return subprocess.run(["node", "--check", str(path)], capture_output=True, text=True)


class TestChamDiem(unittest.TestCase):
    def test_1_file_duoc_goi_deu_ton_tai(self):
        for page in PAGES:
            for link in re.findall(r'(?:src|href)="([^"#]+)"', doc(page)):
                if re.match(r"(https?:|//|data:|mailto:)", link) or "$" in link:
                    continue
                with self.subTest(page=page, link=link):
                    self.assertTrue((ROOT / link.split("?")[0]).is_file())

    def test_2_file_js_dung_cu_phap(self):
        for name in SCRIPTS:
            with self.subTest(file=name):
                result = node_check(ROOT / name)
                self.assertEqual(result.returncode, 0, result.stderr)

    def test_3_js_trong_html_dung_cu_phap(self):
        for page in PAGES:
            blocks = re.findall(r"<script>(.*?)</script>", doc(page), re.S)
            self.assertTrue(blocks, f"{page} khong co doan script nao")
            for code in blocks:
                with self.subTest(page=page), tempfile.TemporaryDirectory() as tmp:
                    path = Path(tmp) / "inline.js"
                    path.write_text(code, encoding="utf-8")
                    result = node_check(path)
                    self.assertEqual(result.returncode, 0, result.stderr)

    def test_4_tong_diem_bang_100(self):
        diem = [int(x) for x in re.findall(r"\{id:'c\d+',.*?max:(\d+)", doc("index.html"))]
        self.assertEqual(len(diem), 5, "Phai co dung 5 tieu chi")
        self.assertEqual(sum(diem), 100, f"Tong diem toi da dang la {sum(diem)}")


if __name__ == "__main__":
    unittest.main()
