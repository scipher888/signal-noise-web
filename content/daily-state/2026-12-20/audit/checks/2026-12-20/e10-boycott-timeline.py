import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e10-boycott-timeline', 'artifact': 'episode', 'type': 'number', 'story': 'Claude boycott', 'quote': "yesterday's backlash against Anthropic blocking future Opus models from language model pretraining research grew into organized developer boycotts over the past twenty-four hours"}


def check(ctx):
    return ctx.need('mitnc', ctx.find('mitnc', r'On December 18, 2026, Anthropic announced'), 'The announcement date does not establish the backlash timeline or a 24-hour transition.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
