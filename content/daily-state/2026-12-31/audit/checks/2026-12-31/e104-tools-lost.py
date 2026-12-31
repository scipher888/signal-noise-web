import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e104-tools-lost', 'artifact': 'episode', 'type': 'attribution', 'story': 'Grok distillation', 'quote': 'Tesla engineers lose tools they rely on because a sibling company broke terms'}


def check(ctx):
    q = ctx.find('spacex', r'If the Times is right, SpaceX broke Anthropic’s rules to improve Grok')
    return ctx.fail('spacex', q, 'The source makes the rule breach conditional on the Times account; the claim states it as settled fact.') if q else ctx.need('spacex', None, 'Source qualifier not found.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
