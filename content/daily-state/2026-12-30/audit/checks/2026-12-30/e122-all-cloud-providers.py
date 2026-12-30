import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e122-all-cloud-providers', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Anthropic telemetry and retention', 'quote': 'every cloud provider battles abuse'}


def check(ctx):
    return ctx.require('framing', r'\b(?:every|all) cloud providers?\b.*(?:combat|prevent|battle|deal with).*abuse', note='Anthropic’s example does not establish a universal claim.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
