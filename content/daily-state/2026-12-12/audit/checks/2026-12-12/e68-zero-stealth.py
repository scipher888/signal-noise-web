import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e68-zero-stealth', 'artifact': 'episode', 'type': 'opinion', 'story': 'King of the Infra', 'quote': 'Sol showed zero stealth'}


def check(ctx):
    return ctx.need('metr', ctx.find('metr', r'Agents beat a cybersecurity professional at taking control of the service, but showed little stealth'), 'The source says little, not zero; assess whether zero is intended as rhetorical emphasis or a literal claim.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
