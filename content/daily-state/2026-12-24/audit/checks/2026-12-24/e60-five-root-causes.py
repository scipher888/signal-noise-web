import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e60-five-root-causes', 'artifact': 'episode', 'type': 'number', 'story': 'METR audit', 'quote': 'Anthropic had not isolated root causes in five METR case studies'}


def check(ctx):
    return ctx.require('metr', r'METR looked at five case studies, and Anthropic hadn’t confidently pinned down a root cause in any of them')


if __name__ == '__main__':
    run_cli(CLAIM, check)
