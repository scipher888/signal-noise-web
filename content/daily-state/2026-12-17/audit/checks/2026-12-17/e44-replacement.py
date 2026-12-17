import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e44-replacement', 'artifact': 'episode', 'type': 'attribution', 'story': 'Four-state lawsuit', 'quote': 'bar replacing humans in high-risk development without proof of safety'}


def check(ctx):
    return ctx.require('four2', r'not replacing humans with AI in the development of high-risk AI systems unless the company can show.*would pose no risk')


if __name__ == '__main__':
    run_cli(CLAIM, check)
