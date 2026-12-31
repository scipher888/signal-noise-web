import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e100-stronger-argument', 'artifact': 'episode', 'type': 'opinion', 'story': 'Grok distillation', 'quote': 'Anthropic and Tesla shareholders have the stronger argument'}


def check(ctx):
    return ctx.need('spacex', ctx.find('spacex', r'Tesla shareholders are getting the downside of it anyway'), 'Which argument is stronger is editorial judgment.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
