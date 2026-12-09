import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e62-easier-adoption', 'artifact': 'episode', 'type': 'comparison', 'story': 'Agent Control Compared', 'quote': 'For organizations already juggling multiple model providers, an open identity standard is far easier to adopt without handing one framework vendor the keys to every internal tool.'}


def check(ctx):
    return ctx.need('anthropic', ctx.find('anthropic', r'a server only needs to trust a company.s identity provider, rather than every agent platform separately'), 'No comparative adoption-effort measurement or organization-specific evidence establishes far easier.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
