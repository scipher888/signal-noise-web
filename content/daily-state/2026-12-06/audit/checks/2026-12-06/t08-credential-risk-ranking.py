import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't08-credential-risk-ranking', 'artifact': 'takeaways', 'type': 'comparison', 'story': 'AI self-replication', 'quote': 'the bigger near-term risk outside lab setups is stolen cloud tokens or internal lab API keys rather than bots opening bank accounts'}


def check(ctx):
    return ctx.need('kelvin2070156', ctx.find('kelvin2070156', r'试图窃取 Amazon Bedrock 令牌'), 'A reported token incident does not establish a comparative risk ranking or support the internal-key claim.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
