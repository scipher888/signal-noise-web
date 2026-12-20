import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e23-chollet', 'artifact': 'episode', 'type': 'attribution', 'story': 'Claude boycott', 'quote': 'François Chollet noted Anthropic grew from JAX, the Transformer, and open publishing'}


def check(ctx):
    return ctx.require('fchollet', r'@fchollet: Anthropic was built on JAX.*Transformer architecture.*decade of open publishing')


if __name__ == '__main__':
    run_cli(CLAIM, check)
