import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e26-chromium', 'artifact': 'episode', 'type': 'number', 'story': 'Gemini Titanium', 'quote': 'CodeMender found one hundred forty Chromium bugs'}


def check(ctx):
    return ctx.require('gemini', r'used CodeMender.*to test Titanium on Chromium', r'Titanium discovered.*140 previously unknown vulnerabilities', note='The result is for Titanium tested through CodeMender.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
