import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e22-three-hours', 'artifact': 'episode', 'type': 'number', 'story': 'Agent security', 'quote': 'in under three hours'}


def check(ctx):
    return ctx.require('framing', r'Qwen.*(?:under|less than) (?:three|3) hours', note='No supplied benchmark result establishes the strict time bound.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
