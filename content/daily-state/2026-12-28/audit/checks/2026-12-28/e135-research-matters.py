import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e135-research-matters', 'artifact': 'episode', 'type': 'opinion', 'story': 'Riemann eight K and Qwen', 'quote': "the researchers' real work matters far more than the viral rumor"}


def check(ctx):
    return ctx.need('riemann', ctx.find('riemann', r'Riemann-8K contains 8,058 proof demonstrations'), 'Relative importance is an editorial judgment.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
