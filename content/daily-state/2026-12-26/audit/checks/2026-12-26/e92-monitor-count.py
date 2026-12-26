import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e92-monitor-count', 'artifact': 'episode', 'type': 'number', 'story': 'Multi-agent drift', 'quote': 'play-acted hostility slipped past three monitors in thirteen of twenty tests'}


def check(ctx):
    return ctx.require('multi', r'20 of the conversations in which Mistral models fantasized', r'Thirteen of the 20.*passed all three monitors that read the entire conversation')


if __name__ == '__main__':
    run_cli(CLAIM, check)
