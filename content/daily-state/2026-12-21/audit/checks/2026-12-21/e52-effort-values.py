import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e52-effort-values', 'artifact': 'episode', 'type': 'comparison', 'story': 'DeClaude backlash', 'quote': 'slashed Opus five point five effort values'}


def check(ctx):
    return ctx.require('addysein2441', r'dropped Opus 5\.5.s effort values \(low 5 → 3, medium 10 → 4, high 15 → 8, and xhigh shrunk from 100 → 25\)', note='Developer allegation.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
