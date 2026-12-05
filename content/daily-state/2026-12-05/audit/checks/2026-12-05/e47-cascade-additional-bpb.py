import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e47-cascade-additional-bpb', 'artifact': 'episode', 'type': 'comparison', 'story': 'Atlantic-CC', 'quote': 'trims best observed bits per byte another five point three to nine point one percent on one billion and two point nine billion parameter runs'}


def check(ctx):
    return ctx.require('atlantic', r'(?=.*best observed bits per byte)(?=.*5\.3\s*%?\s*(?:[–-]|to)\s*9\.1\s*%)(?=.*\b1B\b)(?=.*\b2\.9B\b)(?=.*(?:further|additional|another|beyond))')


if __name__ == '__main__':
    run_cli(CLAIM, check)
