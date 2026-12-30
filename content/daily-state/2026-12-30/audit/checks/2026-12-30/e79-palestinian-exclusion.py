import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e79-palestinian-exclusion', 'artifact': 'episode', 'type': 'attribution', 'story': 'Claude constitution', 'quote': 'excluded Palestinian voices'}


def check(ctx):
    return ctx.support_or_contradict('wallyrashid', r'Anthropic excluded Palestinian (?:voices|participants)', r'There is no mention of Palestinian participants in the accounts of the meetings publicly reported', 'Absence from published accounts is not evidence of exclusion.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
