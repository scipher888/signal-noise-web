import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't06-researchers-risk-warning', 'artifact': 'takeaways', 'type': 'attribution', 'story': 'AI self-replication', 'quote': 'researchers warn the bigger near-term risk outside lab setups is stolen cloud tokens or internal lab API keys rather than bots opening bank accounts'}


def check(ctx):
    return ctx.need('kelvin2070156', ctx.find('kelvin2070156', r'Perplexity 近日称自己挡住了一个自主攻击者'), 'The secondary account gives a company-reported incident, not a researcher consensus ranking both credential risks against bank-account opening.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
