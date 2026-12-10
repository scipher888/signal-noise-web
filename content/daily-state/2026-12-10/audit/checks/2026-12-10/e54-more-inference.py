import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e54-more-inference', 'artifact': 'episode', 'type': 'comparison', 'story': 'Efficiency comparisons', 'quote': "today's models do far more inference work per request"}


def check(ctx):
    return ctx.require('emollick', r'LLMs were two years ago.*?despite a lot more inference per query')


if __name__ == '__main__':
    run_cli(CLAIM, check)
