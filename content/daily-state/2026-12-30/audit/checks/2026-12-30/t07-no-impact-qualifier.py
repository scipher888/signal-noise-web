import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't07-no-impact-qualifier', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'Google intrusion', 'quote': 'no customer, training data, or unreleased models were affected'}


def check(ctx):
    return ctx.support_or_contradict('deepmind', r'no customer data, training data, or unreleased models were affected', r'We have seen no indication that the perpetrator accessed our other models.*unreleased, next-generation offerings', 'No indication of access is narrower and less certain than no impact.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
