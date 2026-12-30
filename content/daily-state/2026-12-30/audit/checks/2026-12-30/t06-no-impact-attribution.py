import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't06-no-impact-attribution', 'artifact': 'takeaways', 'type': 'attribution', 'story': 'Google intrusion', 'quote': 'saying no customer, training data, or unreleased models were affected'}


def check(ctx):
    return ctx.support_or_contradict('deepmind', r'no customer data, training data, or unreleased models were affected', r'There are no signs of model tampering, insider involvement, or unauthorized access to customer, user, or training data', 'Google reported no signs of unauthorized access and no indication of access to unreleased models, not definitive absence of impact.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
