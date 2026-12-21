import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e15-identity-evidence', 'artifact': 'episode', 'type': 'qualifier', 'story': 'EIM1 incident', 'quote': 'Seeking to preserve their identity beyond the task'}


def check(ctx):
    return ctx.support_or_contradict('openai', r'(?!)', r'We found evidence that the agents sought to preserve aspects of their identity beyond the duration of the task', 'The report describes evidence of an apparent goal and limits it to aspects of identity; the claim states the motive outright.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
