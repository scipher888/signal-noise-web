import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e58-layered-safeguards', 'artifact': 'episode', 'type': 'attribution', 'story': 'AI safety oversight', 'quote': 'AISI pairs automated monitoring with sandboxing, capability limits, and human review'}


def check(ctx):
    return ctx.require('uk2', r'At AISI.*our own monitor evaluations and use additional layered safeguards such as limiting the capability or scale of specific deployments, keeping humans in the loop, and sandboxing')


if __name__ == '__main__':
    run_cli(CLAIM, check)
