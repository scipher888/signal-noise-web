import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e89-debugging-advocacy', 'artifact': 'episode', 'type': 'attribution', 'story': 'Weight-space programming', 'quote': 'advocates still prize fast gradient-free debugging'}


def check(ctx):
    return ctx.need('o_lacombe', ctx.find('o_lacombe', r'Seeing SOTA models help debug, specialize, and push open weights further feels like a huge unlock'), 'One advocate praises debugging; the post does not measure speed or establish a broader reaction to the study.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
