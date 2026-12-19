import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e21-internal-package', 'artifact': 'episode', 'type': 'attribution', 'story': 'Anthropic pretraining restrictions', 'quote': 'paired unrestricted internal research models with a six-week pretraining delay, a fourteen-day internal waiting test, and support for federal waiting-period laws'}


def check(ctx):
    return ctx.support_or_contradict('anthropic', r'delayed our next major pretraining run by exactly six weeks', r'We delayed our next major pretraining run by at least six weeks.*testing a 14-day waiting period', 'The delay is a lower bound; internal models lack the described limits, and the quoted legislative proposal does not explicitly say federal.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
