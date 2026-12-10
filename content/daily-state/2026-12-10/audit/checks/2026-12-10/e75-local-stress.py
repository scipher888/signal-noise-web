import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e75-local-stress', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Campus impacts', 'quote': 'Because OpenAI mostly rented capacity, the study cannot measure local grid or water stress at specific campuses'}


def check(ctx):
    return ctx.require('openai', r'This study doesn.t show our total footprint, or how any particular data center affects a community.s water supply or grid', r'Because we.ve rented capacity rather than built our own, we don.t have that data')


if __name__ == '__main__':
    run_cli(CLAIM, check)
