import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e34-banking-law', 'artifact': 'episode', 'type': 'opinion', 'story': 'Agent security', 'quote': 'Counting on banking law to stop rogue software misses how theft works.'}


def check(ctx):
    return ctx.need(None, None, 'Editorial assessment of banking controls.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
