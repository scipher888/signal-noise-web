import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e85-grok-debate', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Grok terms', 'quote': "debate flared over the consumer Terms of Service for SpaceX Super Intelligence's Grok five"}


def check(ctx):
    return ctx.need('tokengremlin', ctx.find('tokengremlin', r'This is the biggest risk of using Grok 5'), 'One commentator’s post does not establish the breadth or intensity of the debate.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
