import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e132-privacy-winner', 'artifact': 'episode', 'type': 'opinion', 'story': 'Grok terms commentary', 'quote': 'privacy critics win the argument outright'}


def check(ctx):
    return ctx.need(None, None, 'Editorial judgment.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
