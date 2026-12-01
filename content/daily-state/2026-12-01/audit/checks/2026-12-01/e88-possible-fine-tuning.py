import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e88-possible-fine-tuning', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Truss', 'quote': 'agents may need fine-tuning to write Truss reliably from documentation alone'}


def check(ctx):
    return ctx.require('btaylor2', r'Curious whether Truss looks familiar enough that an agent can pick it up from the README alone, or whether it needs fine-tuning first', note='The reply raises this as an open possibility, not a measured reliability result.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
