import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e80-zero-severe', 'artifact': 'episode', 'type': 'number', 'story': 'AI math synthesis', 'quote': 'found zero severe semantic mismatches'}


def check(ctx):
    return ctx.require('ai', r'No workflow identified a severity-3-or-4 discrepancy', note='Zero at severity 3 or 4 in the audited sample, not zero disagreements or a project-wide guarantee.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
