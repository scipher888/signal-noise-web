import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e21-chat-scope', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Claude Desktop device check', 'quote': 'without reading chat text'}


def check(ctx):
    q = ctx.find('claude2', r'They also verified that the encrypted binary did not access chat histories')
    if q:
        return ctx.ok('claude2', q, 'Applies to the inspected binary, not all undocumented commands or deployments.')
    return ctx.need('claude', ctx.find('claude', r'no query for chat text, although they could not decode every command'), 'Distinguish evidence from a blanket assurance.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
