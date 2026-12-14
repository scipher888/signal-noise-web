import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e79-anthropic-lean', 'artifact': 'episode', 'type': 'attribution', 'story': 'AI math synthesis', 'quote': "Anthropic's Lean formalization of Fermat's Last Theorem"}


def check(ctx):
    return ctx.require('ai', r'Anthropic.s Lean formali[sz]ation of Fermat.s Last Theorem')


if __name__ == '__main__':
    run_cli(CLAIM, check)
