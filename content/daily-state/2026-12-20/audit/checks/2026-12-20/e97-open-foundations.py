import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e97-open-foundations', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Claude boycott', 'quote': 'build on years of open tooling and publishing'}


def check(ctx):
    return ctx.require('fchollet', r'Anthropic was built on JAX.*a decade of open publishing', note='Supported as Chollet’s account.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
