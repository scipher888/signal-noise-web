import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e78-technical-reality', 'artifact': 'episode', 'type': 'opinion', 'story': 'Technical bottlenecks', 'quote': 'If anything slows an intelligence explosion soon, it is technical reality'}


def check(ctx):
    return ctx.need(None, None, 'Editorial prediction about the dominant bottleneck.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
