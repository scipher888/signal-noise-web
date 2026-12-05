import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e28-no-harm-hypothesis', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Compute thresholds', 'quote': 'if Anthropic shipped strong models below that bar without harm'}


def check(ctx):
    q = ctx.find('krishnanrohit', r'If you have shipped such powerful models and nothing bad has happened, then why would you need to cover even smaller models')
    return ctx.need('krishnanrohit', q, 'The hypothetical is explicit; confirm which bar the artifact refers to. The post’s sentence does not identify it.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
