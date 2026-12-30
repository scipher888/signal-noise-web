import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't14-anthropic-exception-attribution', 'artifact': 'takeaways', 'type': 'attribution', 'story': 'Anthropic retention terms', 'quote': 'Anthropic says eligible internal enterprise uses and Enterprise Frontier Safeguards keep zero-retention exceptions'}


def check(ctx):
    return ctx.support_or_contradict('anthropic2', r'Anthropic (?:says|confirms).*Enterprise Frontier Safeguards (?:keep|retain) zero data retention', r'Anthropic also says its Enterprise Frontier Safeguards can be compatible with zero data retention', 'Conditional compatibility is not a blanket continuation of zero retention for Frontier Safeguards.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
