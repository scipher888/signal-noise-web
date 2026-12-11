import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e19-frontier-delay', 'artifact': 'episode', 'type': 'attribution', 'story': 'Anthropic risk update', 'quote': 'Anthropic delayed pretraining on its next frontier model until January 2027'}


def check(ctx):
    return ctx.require('anthropic', r'Published\s*Dec 10, 2026', r'we’ve delayed pretraining for our next frontier model until January\b', note='January following the December 2026 announcement is January 2027; a further delay was possible.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
