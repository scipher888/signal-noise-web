import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e21-way-cofounder', 'artifact': 'episode', 'type': 'attribution', 'story': 'Skydive', 'quote': 'disability platform The Good Bad Things co-founder Steve Way'}


def check(ctx):
    return ctx.require('openai', r'Steve Way.*co-founders of The Good Bad Things, a platform dedicated to rewriting the story of disability')


if __name__ == '__main__':
    run_cli(CLAIM, check)
