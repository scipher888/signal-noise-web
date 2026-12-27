import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e37-credit-qualifier', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Open versus closed AI', 'quote': 'without crediting collaborating mathematicians'}


def check(ctx):
    return ctx.require('da7_tech', r'mathematicians who worked with Claude and Codex', r'They never credited those mathematicians', note='Supported only as an allegation.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
