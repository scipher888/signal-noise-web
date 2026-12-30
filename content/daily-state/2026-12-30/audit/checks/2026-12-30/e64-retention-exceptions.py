import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e64-retention-exceptions', 'artifact': 'episode', 'type': 'attribution', 'story': 'Anthropic telemetry and retention', 'quote': 'preserves zero-retention exceptions for eligible internal enterprise uses and Enterprise Frontier Safeguards'}


def check(ctx):
    return ctx.require('anthropic2', r'Eligible enterprises can keep their previous terms for internal use', r'Anthropic also says its Enterprise Frontier Safeguards can be compatible with zero data retention', note='Compatibility is conditional, not a guarantee for every deployment.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
