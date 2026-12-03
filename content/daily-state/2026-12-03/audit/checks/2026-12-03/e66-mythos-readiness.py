import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e66-mythos-readiness', 'artifact': 'episode', 'type': 'attribution', 'story': 'Capability debate', 'quote': "Earlier attention around Anthropic's Mythos pushed government readiness"}


def check(ctx):
    return ctx.require('emollick', r'Anthropic making a big deal of Mythos galvanized government action', note='This causal account is Mollick’s assessment.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
