import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e60-open-delegation', 'artifact': 'episode', 'type': 'attribution', 'story': 'Agent Control Compared', 'quote': 'Anthropic and its co-authors want identity and delegation standardized across rival labs and tool servers through an open OAuth extension.'}


def check(ctx):
    return ctx.require('anthropic', r'WAG is proposed as an IETF draft, co-authored by engineers from Anthropic, Defakto, Okta, OpenAI, and Ping Identity', r'an open standard built on OAuth that lets agents access tools and systems with a traceable identity and scoped access', r'any agent platform, MCP server or identity provider can adopt it', r'add support for any agent platform using the protocol extension')


if __name__ == '__main__':
    run_cli(CLAIM, check)
