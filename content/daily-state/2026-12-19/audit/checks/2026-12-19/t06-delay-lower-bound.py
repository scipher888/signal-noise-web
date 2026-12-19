import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't06-delay-lower-bound', 'artifact': 'takeaways', 'type': 'number', 'story': 'Anthropic pretraining restrictions', 'quote': 'a six-week pretraining delay'}


def check(ctx):
    return ctx.support_or_contradict('anthropic', r'delayed our next major pretraining run by exactly six weeks', r'delayed our next major pretraining run by at least six weeks', 'The claim drops at least.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
