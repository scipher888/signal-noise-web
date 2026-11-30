import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e04-most-builders', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Agent memory', 'quote': 'most AI builders have treated the conversation window as the place where an agent lives and remembers'}


def check(ctx):
    s = ctx.find('bottega', r'Most agents\s+make that context the agent.s memory')
    return ctx.fail('bottega', s, 'Most agents is not a count of most AI builders.') if s else ctx.need('bottega', None, 'Builder prevalence unverified.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
