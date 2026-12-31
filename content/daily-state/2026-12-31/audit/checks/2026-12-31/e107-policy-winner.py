import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e107-policy-winner', 'artifact': 'episode', 'type': 'opinion', 'story': 'Gemini breach', 'quote': 'critics like Alexey Fateev win the policy debate'}


def check(ctx):
    return ctx.need('superalesha', ctx.find('superalesha', r'In effect big incumbents win by default'), 'Who wins the debate is editorial judgment.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
