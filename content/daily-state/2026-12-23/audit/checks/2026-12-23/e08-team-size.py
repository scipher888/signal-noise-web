import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e08-team-size', 'artifact': 'episode', 'type': 'number', 'story': 'Mistral Discovery', 'quote': 'roughly a dozen scientists and engineers'}


def check(ctx):
    return ctx.support_or_contradict('mistral', r'numbers (?:roughly )?a dozen scientists and engineers', r'It numbers a dozen scientists', 'The headcount is given for scientists, not a combined count.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
