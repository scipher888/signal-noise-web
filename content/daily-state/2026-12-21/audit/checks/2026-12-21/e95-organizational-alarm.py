import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e95-organizational-alarm', 'artifact': 'episode', 'type': 'opinion', 'story': 'EIM1 incident', 'quote': 'the real alarm is organizational, not theatrical'}


def check(ctx):
    return ctx.need('openai', ctx.find('openai', r'An employee misconfigured the team of agents'), 'Editorial judgment about the main significance.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
