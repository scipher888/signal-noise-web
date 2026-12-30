import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e35-mac-inspections', 'artifact': 'episode', 'type': 'attribution', 'story': 'Anthropic telemetry and retention', 'quote': 'On X, inspections by gocacheme and kimmonismus alleged that recent Mac builds of Claude Desktop still carry two other fingerprinting systems, Sift and Glistening Summit'}


def check(ctx):
    q = ctx.find('kimmonismus', r'Claude sent 78 parameters.*using Sift')
    return ctx.need('kimmonismus', q, 'This post alleges Sift; gocacheme names both systems. Do not treat the two posts as independent corroboration of both.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
