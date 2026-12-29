import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e32-sunday-teardown', 'artifact': 'episode', 'type': 'attribution', 'story': 'Umber Finch', 'quote': "Sunday's teardown of the hidden Umber Finch module in Claude Desktop"}


def check(ctx):
    return ctx.require('anthropic2', r'In December 2026, LiteLoaderCC found an encrypted module called Umber Finch inside Claude Desktop', r'(?:Sunday|December 27).*?(?:LiteLoaderCC|teardown|Umber Finch)', note='The discovery is documented, but the supplied README does not date the teardown to Sunday.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
