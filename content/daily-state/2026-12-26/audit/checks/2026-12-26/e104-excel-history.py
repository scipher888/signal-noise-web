import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e104-excel-history', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Claude protein data', 'quote': "software quietly mutated data behind scientists' backs"}


def check(ctx):
    return ctx.need(None, None, 'In context this refers to the Excel incident, which the supplied sources do not document.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
