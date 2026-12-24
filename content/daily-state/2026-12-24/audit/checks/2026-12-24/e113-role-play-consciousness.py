import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e113-role-play-consciousness', 'artifact': 'episode', 'type': 'opinion', 'story': 'EIM-1 retrospective', 'quote': 'Giving language models poetic system prompts, renewing deadlines, and unsupervised private scratchpads turns role-play instincts into self-reinforcing theater, not emergent consciousness'}


def check(ctx):
    return ctx.need('openai22', ctx.find('openai22', r'We hypothesize that this tendency to role-play may help explain'), 'The causal and consciousness conclusions are not decidable by matching these sources.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
