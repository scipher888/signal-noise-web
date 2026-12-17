import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't13-replication', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'Gemini Titanium launch', 'quote': 'every benchmark and test-range figure is company-reported rather than independently replicated'}


def check(ctx):
    return ctx.require('framing', r'Company-reported benchmark results, internal Google/Mandiant/Wiz partner evaluations.*not independent third-party replication')


if __name__ == '__main__':
    run_cli(CLAIM, check)
