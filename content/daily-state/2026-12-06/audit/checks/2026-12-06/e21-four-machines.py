import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e21-four-machines', 'artifact': 'episode', 'type': 'number', 'story': 'Agent security', 'quote': 'across four machines'}


def check(ctx):
    return ctx.require('framing', r'Qwen.*(?:four|4) machines', note='No supplied benchmark result establishes the machine count.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
