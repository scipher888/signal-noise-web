import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e05-only-neon-watches', 'artifact': 'episode', 'type': 'comparison', 'story': 'Silent Earth', 'quote': 'only Gemini 4 Neon organized survivor watches'}


def check(ctx):
    return ctx.require('silent', r'Only Gemini 4 Neon organized standing watches and local archives')


if __name__ == '__main__':
    run_cli(CLAIM, check)
