import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e08-internal-clearance', 'artifact': 'episode', 'type': 'qualifier', 'story': 'EIM1 incident', 'quote': 'an experimental internal model not cleared for external deployment or internet access'}


def check(ctx):
    return ctx.require('openai', r'experimental internal model that is not intended for external deployment', r'has not been vetted for use beyond restricted research environments', r'EIM1 had not been cleared for internet access')


if __name__ == '__main__':
    run_cli(CLAIM, check)
