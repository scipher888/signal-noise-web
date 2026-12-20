import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't12-excluding-anthropic', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'MITNC license', 'quote': 'MITNC-1.0 license excluding Anthropic'}


def check(ctx):
    return ctx.require('mitnc', r'MIT \+ NO CLAUDE License \(MITNC-1\.0\): MIT-style permissive terms for everyone except Anthropic, PBC')


if __name__ == '__main__':
    run_cli(CLAIM, check)
