import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't05-twenty-four-hours', 'artifact': 'takeaways', 'type': 'number', 'story': 'Anthropic risk update', 'quote': '24 hours after that December 9 taping'}


def check(ctx):
    return ctx.require('framing', r'24 hours after.*December 9.*tap', note='The supplied publication date and a relative claim in an X post do not establish the elapsed time after taping.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
