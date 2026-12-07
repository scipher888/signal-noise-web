import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e07-rhetorical-question', 'artifact': 'episode', 'type': 'quote', 'story': 'Daily State of AI', 'quote': 'when should software follow orders, and who gets to write the rules?'}


def check(ctx):
    return ctx.need(None, None, 'Editorial question with no source speaker identified.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
