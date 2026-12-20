import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e28-policy-rationale', 'artifact': 'episode', 'type': 'attribution', 'story': 'Claude boycott', 'quote': "Anthropic's December 18th policy argued the block curbs runaway risks while leaving general coding open"}


def check(ctx):
    return ctx.need('mitnc', ctx.find('mitnc', r'On December 18, 2026, Anthropic announced'), 'The repository describes the restriction but not both parts of Anthropic’s stated rationale and coding carve-out.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
