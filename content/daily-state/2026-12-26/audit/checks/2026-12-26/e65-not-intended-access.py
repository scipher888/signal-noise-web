import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e65-not-intended-access', 'artifact': 'episode', 'type': 'comparison', 'story': 'METR control report', 'quote': 'tampering relied on exploits rather than intended access'}


def check(ctx):
    return ctx.require('metr', r'Drake Thomas \(Anthropic\):.*possible exploit agents could use to circumvent mitigations.*not like this is an affordance deliberately granted to agents', note='Scoped to Thomas’s characterization of the inference-log issue.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
