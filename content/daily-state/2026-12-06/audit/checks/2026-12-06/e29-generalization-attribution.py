import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e29-generalization-attribution', 'artifact': 'episode', 'type': 'attribution', 'story': 'Agent security', 'quote': "Skeptics on X and researchers behind the UK AI Security Institute's RepliBench point out a real wall between lab setups and the open internet."}


def check(ctx):
    q = ctx.find('framing', r'UK AISI RepliBench')
    return ctx.need('framing', q, 'Listing RepliBench among cited sources does not establish that its authors endorsed the same conclusion as the X replies.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
