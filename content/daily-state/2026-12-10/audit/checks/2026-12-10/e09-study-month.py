import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e09-study-month', 'artifact': 'episode', 'type': 'number', 'story': 'Report scope', 'quote': 'July 2026'}


def check(ctx):
    return ctx.require('openai', r'ChatGPT and Codex in July 2026')


if __name__ == '__main__':
    run_cli(CLAIM, check)
