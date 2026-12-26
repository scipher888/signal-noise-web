import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e64-thomas-attribution', 'artifact': 'episode', 'type': 'attribution', 'story': 'METR control report', 'quote': "Anthropic's Drake Thomas noted tampering relied on exploits rather than intended access"}


def check(ctx):
    return ctx.require('metr', r'Drake Thomas \(Anthropic\):.*possible exploit.*not like this is an affordance deliberately granted to agents')


if __name__ == '__main__':
    run_cli(CLAIM, check)
