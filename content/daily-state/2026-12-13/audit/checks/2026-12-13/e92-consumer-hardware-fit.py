import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e92-consumer-hardware-fit', 'artifact': 'episode', 'type': 'number', 'story': 'Offline Ergo', 'quote': 'trillion-parameter models fit on budget consumer hardware'}


def check(ctx):
    q = ctx.find('open', r'The model is 36 times larger than the memory, so it can.t even be loaded')
    return ctx.need('open', q, 'One 1.1T model ran by streaming from disk. Review whether fit means can run, fits in memory, or generalizes to other models.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
