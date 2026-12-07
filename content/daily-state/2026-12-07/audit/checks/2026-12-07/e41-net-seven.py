import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e41-net-seven', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Writer study', 'quote': 'narrowing a net seven payment clause to undisputed amounts'}


def check(ctx):
    return ctx.require('claude', r'Opus 5\.5 quietly changed Net 7 to apply only to “all undisputed amounts,”')


if __name__ == '__main__':
    run_cli(CLAIM, check)
