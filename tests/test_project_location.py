"""Keep personal projects outside the public Voiceframe source directory."""
import argparse
import importlib.util
import os
from pathlib import Path, PureWindowsPath
from types import SimpleNamespace
from unittest.mock import patch
import subprocess
import sys
import tempfile
import unittest

INIT = Path(__file__).resolve().parents[1] / 'skills/voiceframe/scripts/init_project.py'


class ProjectLocation(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.home = Path(temp.name).resolve()
        self.checkout = self.home / 'code' / 'voiceframe'
        self.checkout.mkdir(parents=True)
        self.projects = self.home / ('Videos' if os.name == 'nt' else 'Movies') / 'voiceframe' / 'projects'

    def create(self, *args, check=True):
        return subprocess.run(
            [sys.executable, INIT, *args], cwd=self.checkout,
            env={**os.environ, 'HOME': str(self.home), 'USERPROFILE': str(self.home)},
            text=True, capture_output=True, check=check, timeout=10)

    def test_name_creates_private_project_without_overwriting(self):
        out = self.create('demo', '--style', 'tech-suspense')
        project = self.projects / 'demo'
        self.assertEqual(Path(out.stdout.strip()), project)
        self.assertFalse((self.checkout / 'demo').exists())
        self.assertTrue((self.projects.parent / 'shared/video-assets').is_dir())
        self.assertTrue((self.projects.parent / 'exports').is_dir())
        self.assertTrue((project / 'preview.py').is_file())
        script = project / 'SCRIPT.md'
        script.write_text('keep me', encoding='utf-8')
        self.assertNotEqual(self.create('demo', check=False).returncode, 0)
        self.assertEqual(script.read_text(encoding='utf-8'), 'keep me')

    def test_explicit_paths_remain_explicit(self):
        for argument, target in [
            ('./demo', self.checkout / 'demo'),
            ('../sibling', self.checkout.parent / 'sibling'),
            ('nested/project', self.checkout / 'nested/project'),
            ('~/custom', self.home / 'custom'),
            (self.home / 'absolute', self.home / 'absolute'),
        ]:
            with self.subTest(argument=argument):
                self.assertEqual(Path(self.create(argument).stdout.strip()), target)
                self.assertRegex((target / 'README.md').read_text(encoding='utf-8'),
                                 r'创建日期 \d{4}-\d{2}-\d{2}')
        self.assertFalse(self.projects.exists())

    def test_windows_paths_without_a_windows_filesystem(self):
        spec = importlib.util.spec_from_file_location('init_project', INIT)
        init = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(init)

        class WindowsPath(PureWindowsPath):
            @classmethod
            def home(cls):
                return cls('C:/Users/示例 User')

            def expanduser(self):
                return self

        with patch.object(init, 'os', SimpleNamespace(name='nt')), patch.object(init, 'Path', WindowsPath):
            self.assertEqual(init.project_path('样片 01'), WindowsPath.home() / 'Videos/voiceframe/projects/样片 01')
            for value in [r'D:\视频 项目\demo', r'\\studio\share\项目', r'.\demo', r'..\demo']:
                self.assertEqual(init.project_path(value), WindowsPath(value))
            with self.assertRaises(argparse.ArgumentTypeError):
                init.project_path('D:demo')
