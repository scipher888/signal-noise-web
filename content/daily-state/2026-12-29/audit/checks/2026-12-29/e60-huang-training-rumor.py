import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e60-huang-training-rumor', 'artifact': 'episode', 'type': 'attribution', 'story': 'Nvidia rumor', 'quote': 'an unverified viral rumor on X claimed Nvidia chief executive Jensen Huang is secretly training an open-weight frontier model on unreleased GPUs'}


def check(ctx):
    q = ctx.find('kcapitalx', r'Jensen Huang has personally been working behind the scenes on a frontier AI model')
    return ctx.fail('kcapitalx', q, 'The post says Huang is working on it and the model is being trained before other labs get GPU access; it does not say he personally trains it or that the GPUs are unreleased.') if q else ctx.need('kcapitalx', None, 'Need the wording about Huang’s role and GPU availability.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
