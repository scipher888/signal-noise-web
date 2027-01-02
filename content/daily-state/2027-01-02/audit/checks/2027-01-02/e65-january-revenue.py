import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e65-january-revenue', 'artifact': 'episode', 'type': 'number', 'story': 'Willison review', 'quote': 'one billion dollars in January twenty twenty-five run-rate revenue'}


def check(ctx):
    return ctx.require('simonw', r'In January 2025 their .run-rate revenue. \(defined here\) was \$1bn')


if __name__ == '__main__':
    run_cli(CLAIM, check)
