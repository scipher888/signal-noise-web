import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e26-one-company', 'artifact': 'episode', 'type': 'number', 'story': 'Claude boycott', 'quote': 'it targets one company'}


def check(ctx):
    return ctx.require('mitnc', r'MIT-style permissive terms for everyone except Anthropic, PBC', note='One named company; the terms also cover related entities and operations.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
