import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e13-opus-ceiling', 'artifact': 'episode', 'type': 'comparison', 'story': 'Anthropic pretraining restrictions', 'quote': 'keeping public releases near Claude Opus 5.5 in AI research'}


def check(ctx):
    return ctx.support_or_contradict('anthropic', r'publicly released models (?:are|remain) near Claude Opus 5\.5 across AI research', r'Both measures are designed to keep these models from advancing substantially beyond the capabilities of Claude Opus 5\.5 in this area', 'The source states a design goal for the targeted area, not a demonstrated ceiling across AI research.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
