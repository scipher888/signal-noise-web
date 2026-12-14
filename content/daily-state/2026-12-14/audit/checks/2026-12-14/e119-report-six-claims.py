import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e119-report-six-claims', 'artifact': 'episode', 'type': 'number', 'story': 'Amodei and Model 7', 'quote': 'your own safety report weakens six of eight claims'}


def check(ctx):
    return ctx.require('thezvi', r'Lining up this update with the previous report, how are our eight safety claims doing', r'Six out of eight arguments are now weaker than they were before', note='The tally is Zvi’s reading of the report, not a company-published count.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
