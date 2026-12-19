import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't03-public-gains', 'artifact': 'takeaways', 'type': 'attribution', 'story': 'Anthropic pretraining restrictions', 'quote': 'already limits public gains near Opus 5.5'}


def check(ctx):
    return ctx.support_or_contradict('anthropic', r'public models already remain near.*Opus 5\.5', r'Both measures are designed to keep these models from advancing substantially beyond the capabilities of Claude Opus 5\.5 in this area', 'Training changes are already in place, but the Opus comparison is a design goal, not a demonstrated result.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
