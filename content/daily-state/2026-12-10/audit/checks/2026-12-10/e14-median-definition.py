import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e14-median-definition', 'artifact': 'episode', 'type': 'number', 'story': 'Median query', 'quote': 'half of requests use less and half use more'}


def check(ctx):
    return ctx.require('openai', r'the median, or typical query \(half used less, half used more\)')


if __name__ == '__main__':
    run_cli(CLAIM, check)
