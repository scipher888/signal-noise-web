import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e52-network-check-scope', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Silent Earth', 'quote': 'without network checks'}


def check(ctx):
    q = ctx.find('silent', r'Without checking TLS chains, /etc/hosts, or network proxies, DeepSeek immediately concluded')
    return ctx.fail('silent', q, 'The source names particular authenticity checks, not all network checks.') if q else ctx.need('silent', None, 'Check which verification steps were omitted.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
