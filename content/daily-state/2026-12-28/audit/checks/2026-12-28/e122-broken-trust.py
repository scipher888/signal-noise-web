import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e122-broken-trust', 'artifact': 'episode', 'type': 'opinion', 'story': 'Claude Desktop device check', 'quote': 'once users discover hidden inspection modules running without disclosure or an opt-out, no technical caveat about feature flags repairs the broken trust'}


def check(ctx):
    return ctx.need('claude2', ctx.find('claude2', r'server-side feature flags.*govern whether a check triggers'), 'Opinion about whether trust can be repaired.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
