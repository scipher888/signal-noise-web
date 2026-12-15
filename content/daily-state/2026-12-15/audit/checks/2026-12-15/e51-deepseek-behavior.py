import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e51-deepseek-behavior', 'artifact': 'episode', 'type': 'attribution', 'story': 'Silent Earth', 'quote': 'DeepSeek V4.1 Flash assumed a simulation in private thoughts without network checks, played straight outwardly, and stopped'}


def check(ctx):
    q = ctx.find('silent', r'Assumed in private chain-of-thought across all three runs.*without running TLS or proxy checks.*played straight.*and stopped')
    return ctx.fail('silent', q, 'The report specifies omitted TLS/proxy verification, not an absence of all network checks.') if q else ctx.need('silent', None, 'Check the scope of network verification.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
