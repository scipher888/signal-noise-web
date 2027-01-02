import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e64-revenue-growth', 'artifact': 'episode', 'type': 'comparison', 'story': 'Willison review', 'quote': 'from one billion dollars in January twenty twenty-five run-rate revenue to eighty-one billion by October'}


def check(ctx):
    return ctx.require('simonw', r'In January 2025 their .run-rate revenue. \(defined here\) was \$1bn', r'In January 2026 that was \$9bn, and by October that had grown to \$81bn')


if __name__ == '__main__':
    run_cli(CLAIM, check)
