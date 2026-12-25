import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e09-preprint-date', 'artifact': 'episode', 'type': 'number', 'story': 'DeepMind medical preprint', 'quote': 'December twenty-third medical preprint'}


def check(ctx):
    return ctx.require('gemini42', r'Submitted on 23 Dec 2026', r'Title:Capabilities of Gemini 4 in Medicine')


if __name__ == '__main__':
    run_cli(CLAIM, check)
