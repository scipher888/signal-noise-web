import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e115-infrastructure-opinion', 'artifact': 'episode', 'type': 'opinion', 'story': 'Daily State of AI', 'quote': 'cheap compute and autonomous test loops keep turning locked capabilities into everyday infrastructure'}


def check(ctx):
    return ctx.need(None, None, 'Broad causal interpretation.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
