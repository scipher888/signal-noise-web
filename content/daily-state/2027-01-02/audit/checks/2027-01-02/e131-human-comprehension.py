import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e131-human-comprehension', 'artifact': 'episode', 'type': 'comparison', 'story': 'Willison review commentary', 'quote': 'generation speed starts outrunning human comprehension'}


def check(ctx):
    return ctx.need('simonw', ctx.find('simonw', r'If you.re not reading the code that is produced by your agents, how can you verify its quality'), 'The review raises verification concerns without measuring a rate of human comprehension.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
