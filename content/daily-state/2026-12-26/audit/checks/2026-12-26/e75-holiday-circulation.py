import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e75-holiday-circulation', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Multi-agent drift', 'quote': "a December eighteenth LessWrong study circulating alongside Rohit Krishnan's Building Worlds and holiday X threads"}


def check(ctx):
    return ctx.need('multi', ctx.find('multi', r'18th Dec 2026'), 'The date is documented; co-circulation across holiday threads requires human review.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
