import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't13-erdil-affiliation', 'artifact': 'takeaways', 'type': 'attribution', 'story': 'AI takeoff and treaties', 'quote': "DeepMind's Ege Erdil"}


def check(ctx):
    return ctx.require('framing', r'DeepMind.s Ege Erdil|Ege Erdil.*DeepMind', note='The framing gives no affiliation for Erdil.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
