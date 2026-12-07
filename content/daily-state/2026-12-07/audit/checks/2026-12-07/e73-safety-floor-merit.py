import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e73-safety-floor-merit', 'artifact': 'episode', 'type': 'opinion', 'story': 'Frontier AI regulation', 'quote': 'binding safety floors have real merit'}


def check(ctx):
    return ctx.need('anthropic', ctx.find('anthropic', r'any federal bill should primarily be a floor rather than a ceiling'), 'Policy judgment.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
