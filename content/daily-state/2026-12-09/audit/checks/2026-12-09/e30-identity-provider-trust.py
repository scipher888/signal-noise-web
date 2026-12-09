import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e30-identity-provider-trust', 'artifact': 'episode', 'type': 'comparison', 'story': 'Anthropic Authorization', 'quote': "Putting an identity provider in the middle means tool servers only need to trust a company's existing identity layer rather than integrating every agent vendor separately."}


def check(ctx):
    return ctx.require('anthropic', r'Identity providers sit between agents and MCP servers, so a server only needs to trust a company.s identity provider, rather than every agent platform separately', note='The trust comparison is for MCP servers in the described federation setup.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
