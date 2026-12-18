import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e08-yesterday', 'artifact': 'episode', 'type': 'attribution', 'story': 'Claude Conjectures', 'quote': 'Anthropic yesterday launched Claude Conjectures'}


def check(ctx):
    return ctx.require('claude', r'Published\s*Dec 17, 2026', r'now sharing a curated list of several hundred of these candidates as Claude Conjectures', note='Yesterday is relative to the December 18 scan.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
