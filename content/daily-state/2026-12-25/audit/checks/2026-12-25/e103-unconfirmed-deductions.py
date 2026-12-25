import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e103-unconfirmed-deductions', 'artifact': 'episode', 'type': 'qualifier', 'story': 'OpenAI capability index', 'quote': 'deductions OpenAI has not confirmed'}


def check(ctx):
    return ctx.require('deredleritt3r', r'External commentator; inference about hours spent on math results is author.s own deduction', note='The snapshot identifies the hours claim as the author’s deduction, not an OpenAI result.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
