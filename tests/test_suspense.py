"""Exercise the optional style without editing an existing project or calling TTS."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
import wave

SCRIPTS = Path(__file__).resolve().parents[1] / 'skills/voiceframe/scripts'


class Suspense(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.project = Path(folder.name) / '中文 project'

    def tool(self, path, *args, check=True):
        return subprocess.run([sys.executable, path, *args], check=check,
                              text=True, capture_output=True, timeout=20)

    def test_defaults_and_existing_files(self):
        init = SCRIPTS / 'init_project.py'
        self.tool(init, self.project)
        self.assertFalse((self.project / 'preview.py').exists())
        script = self.project / 'SCRIPT.md'
        original = script.read_bytes()
        result = self.tool(init, self.project, '--style', 'tech-suspense', check=False)
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual(script.read_bytes(), original)

    def test_preview_and_narration(self):
        self.tool(SCRIPTS / 'init_project.py', self.project, '--style', 'tech-suspense',
                  '--adapter', 'hyperframes')
        self.assertTrue((self.project / 'index.html.template').exists())
        self.assertTrue((self.project / 'style-reference.jpg').is_file())
        out = self.tool(SCRIPTS / 'gen_voice.py', '--project', self.project, '--dry-run')
        lines = json.loads(out.stdout)['lines']
        self.assertEqual(len(lines), 10)
        self.assertFalse(any('镜头 |' in l['text'] for l in lines))
        self.tool(self.project / 'preview.py')
        with wave.open(str(self.project / 'suspense.wav')) as wav:
            self.assertEqual(wav.getnframes(), 29.5 * wav.getframerate())
            wav.setpos(round(9.4 * wav.getframerate()))
            self.assertFalse(any(wav.readframes(24000)))
            self.assertTrue(any(wav.readframes(12000)))
        script = self.project / 'SCRIPT.md'
        script.write_text('## Line 1 (Frame 1)\n镜头 | 1.25 | impact | 迁移 | 旧库能删吗？\n\n'
                          '    完成了。</script>\n', encoding='utf-8')
        self.tool(self.project / 'preview.py')
        with wave.open(str(self.project / 'suspense.wav')) as wav:
            self.assertEqual(wav.getnframes(), 30000)
        page = (self.project / 'preview.html').read_text(encoding='utf-8')
        self.assertIn('旧库能删吗？', page)
        self.assertNotIn('审查请求', page)
        self.assertEqual(page.count('</script>'), 1)
        script.write_text('## Line 1\n镜头 | -1 | calm | 迁移 | 测试\n', encoding='utf-8')
        self.assertNotEqual(self.tool(self.project / 'preview.py', check=False).returncode, 0)
