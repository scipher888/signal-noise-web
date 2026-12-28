import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e28-critics', 'artifact': 'episode', 'type': 'attribution', 'story': 'Claude Desktop device check', 'quote': "Critics including Symbolic Software's Nadim Kobeissi and anti-tamper developer Bobopig objected"}


def check(ctx):
    a = ctx.find('claude', r'Kobeissi wrote on X')
    b = ctx.find('bobopig57', r'I draw the line at a chat app letting a remote server unlock a live inventory')
    if a and b and ctx.find('claude', r'Nadim Kobeissi is a director of Symbolic Software') and ctx.find('bobopig57', r'Independent game/anti-tamper developer'):
        return ctx.ok('claude', a, 'Bobopig separately wrote: ' + b)
    return ctx.need('claude', a, 'Verify both critics and affiliations.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
