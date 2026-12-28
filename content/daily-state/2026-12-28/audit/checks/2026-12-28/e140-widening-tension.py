import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e140-widening-tension', 'artifact': 'episode', 'type': 'opinion', 'story': 'Closing synthesis', 'quote': "today's stories highlight a widening tension between quiet gatekeeping and inspectable guarantees"}


def check(ctx):
    return ctx.need(None, None, 'Editorial synthesis; no trend measure is supplied.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
