import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e146-silent-omissions-opinion', 'artifact': 'episode', 'type': 'opinion', 'story': 'DeepMind medical preprint', 'quote': 'Medicine punishes the last five percent of silent omissions, not the average rubric score'}


def check(ctx):
    return ctx.need('gemini4', ctx.find('gemini4', r'fluent text can hide silent omissions and unsupported claims'), 'Rhetorical comparison, not a measured clinical threshold.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
