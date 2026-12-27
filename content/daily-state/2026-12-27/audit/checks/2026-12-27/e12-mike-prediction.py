import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e12-mike-prediction', 'artifact': 'episode', 'type': 'attribution', 'story': 'Nvidia strategy', 'quote': 'Mike Investing predicted Nvidia hits ten trillion dollars on recurring global revenue'}


def check(ctx):
    return ctx.require('mrmikeinvesting', r'@MrMikeInvesting: This playbook is how \$NVDA will become a \$10T company', r'\$NVDA will receive a recurring % of the global economy under high margin revenues')


if __name__ == '__main__':
    run_cli(CLAIM, check)
