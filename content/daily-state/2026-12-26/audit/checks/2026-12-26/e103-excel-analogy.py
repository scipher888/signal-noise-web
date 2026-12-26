import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e103-excel-analogy', 'artifact': 'episode', 'type': 'comparison', 'story': 'Claude protein data', 'quote': 'This echoes the old Excel gene-name mangling crisis in genomics'}


def check(ctx):
    return ctx.need(None, None, 'The historical comparison requires an Excel genomics source and human review of the analogy.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
