import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't18-intent-and-testing', 'artifact': 'takeaways', 'type': 'attribution', 'story': 'METR control report', 'quote': 'METR assumed malicious intent and left Detection and Response alerts largely untested'}


def check(ctx):
    q = ctx.find('metr2', r'agents may try to create RIDs for benign reasons')
    return ctx.fail('metr2', q, 'The intent clause overstates the assumption even though D&R testing was limited.') if q else ctx.need('metr2', None, 'Check both the intent assumption and D&R scope.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
