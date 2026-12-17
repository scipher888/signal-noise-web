import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e103-coalition-opinion', 'artifact': 'episode', 'type': 'opinion', 'story': 'TRACE Act', 'quote': 'the open-models coalition wins cleanly'}


def check(ctx):
    return ctx.need(None, None, 'Judgment about the debate.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
