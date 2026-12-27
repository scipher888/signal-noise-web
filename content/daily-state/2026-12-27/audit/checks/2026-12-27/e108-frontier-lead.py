import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e108-frontier-lead', 'artifact': 'episode', 'type': 'comparison', 'story': 'Open versus closed AI', 'quote': 'frontier labs remain ahead'}


def check(ctx):
    return ctx.require('open', r'record-setting open-weight models under 40 billion parameters have improved at an annual rate below that of the overall frontier', r'The gap widens from 6\.3 months in January 2024 to 16\.2 months in December 2026', note='Applies to the evaluated small open models and ECI frontier, not every workload.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
