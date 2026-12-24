import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e13-limits-and-inspections', 'artifact': 'episode', 'type': 'attribution', 'story': 'Federal AI agency', 'quote': 'setting capability limits with safety cases and lab inspections'}


def check(ctx):
    return ctx.require('sama', r'set common capability limits for the most powerful AI systems, with safety case requirements for advancing beyond them', r'able to inspect development at the companies it regulates')


if __name__ == '__main__':
    run_cli(CLAIM, check)
