import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e59-ambient-span-of-control', 'artifact': 'episode', 'type': 'opinion', 'story': 'Organizational Agents', 'quote': "Ambient agents like Meta's Muse and OpenAI's dots hint at bypassing span-of-control limits"}


def check(ctx):
    q = ctx.find('mollick', r'You can see the beginnings of this in the personal agents that launched this fall, like Meta.s Muse and OpenAI.s dots')
    return ctx.need('mollick', q, 'This is a forecast about organizational effects, not a measured change in span of control.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
