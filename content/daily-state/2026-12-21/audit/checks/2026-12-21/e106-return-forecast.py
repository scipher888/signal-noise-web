import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e106-return-forecast', 'artifact': 'episode', 'type': 'opinion', 'story': 'DeClaude backlash', 'quote': 'If Opus five point six wins benchmarks anyway, many developers will return'}


def check(ctx):
    return ctx.need('addysein2441', ctx.find('addysein2441', r'how long does .Delete Claude. actually survive'), 'Conditional prediction about future user behavior.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
