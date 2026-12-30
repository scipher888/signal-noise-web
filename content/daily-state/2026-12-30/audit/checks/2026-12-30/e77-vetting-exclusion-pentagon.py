import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e77-vetting-exclusion-pentagon', 'artifact': 'episode', 'type': 'attribution', 'story': 'Claude constitution', 'quote': "Critics argue Anthropic failed to vet Navon's public record, excluded Palestinian voices, and contradicted its February Pentagon refusal on autonomous weapons by consulting a supporter of autonomous targeting"}


def check(ctx):
    q = ctx.find('wallyrashid', r'There is no mention of Palestinian participants in the accounts of the meetings publicly reported')
    return ctx.fail('wallyrashid', q, 'The cited critique reports no public mention, not confirmed exclusion, and distinguishes undisclosed vetting from proof that no vetting occurred.') if q else ctx.need('wallyrashid', None, 'Verify all three attributed criticisms.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
