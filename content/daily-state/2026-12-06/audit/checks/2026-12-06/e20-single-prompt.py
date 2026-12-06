import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e20-single-prompt', 'artifact': 'episode', 'type': 'number', 'story': 'Agent security', 'quote': 'from a single prompt'}


def check(ctx):
    return ctx.require('framing', r'Qwen.*(?:single prompt|\bone prompt)', note='No supplied benchmark result establishes the prompt count.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
