import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't11-mollick-summary', 'artifact': 'takeaways', 'type': 'attribution', 'story': 'Mollick commentary', 'quote': 'Ethan Mollick notes the 0.33 watt-hour median matches language models from two years ago despite heavier inference per request'}


def check(ctx):
    return ctx.require('emollick', r'median query of 0\.33 Wh is exactly where LLMs were two years ago.*?despite a lot more inference per query')


if __name__ == '__main__':
    run_cli(CLAIM, check)
