import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e13-joint-agencies', 'artifact': 'episode', 'type': 'attribution', 'story': 'Industry warning', 'quote': 'a joint warning from the NSA, CISA, and the Office of the National Cyber Director'}


def check(ctx):
    return ctx.require('framing', r'Official U\.S\. government joint press release from ONCD, NSA, and CISA')


if __name__ == '__main__':
    run_cli(CLAIM, check)
