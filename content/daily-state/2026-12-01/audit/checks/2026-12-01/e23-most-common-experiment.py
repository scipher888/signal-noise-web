import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e23-most-common-experiment', 'artifact': 'episode', 'type': 'comparison', 'story': 'AI Teammates', 'quote': 'The most common experiment puts AI into group chat as a teammate'}


def check(ctx):
    q = ctx.find('mollick', r'The AI Labs have been very active in the top left quadrant')
    if q:
        return ctx.fail('mollick', q, 'Activity in one quadrant does not establish that group-chat teammates are the most common experiment.')
    return ctx.need('mollick', None, 'Look for comparative adoption evidence.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
