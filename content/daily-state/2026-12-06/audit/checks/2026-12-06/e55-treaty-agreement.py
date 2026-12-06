import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e55-treaty-agreement', 'artifact': 'episode', 'type': 'attribution', 'story': 'AI geopolitics', 'quote': 'both agreed on the central strategic mistake: treating AI as a zero-sum weapon to cripple China destroys any path to a future global treaty'}


def check(ctx):
    return ctx.need('framing', ctx.find('framing', r'Dwarkesh Podcast.*US-China coordination'), 'A topic listing establishes neither agreement nor the categorical claim that all treaty paths would be destroyed.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
