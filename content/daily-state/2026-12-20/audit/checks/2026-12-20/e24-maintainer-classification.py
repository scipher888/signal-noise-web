import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e24-maintainer-classification', 'artifact': 'episode', 'type': 'attribution', 'story': 'Claude boycott', 'quote': 'MITNC maintainers note the license is source-available rather than OSI-approved open source because it targets one company'}


def check(ctx):
    return ctx.require('mitnc', r'Source-available, not OSI Open Source.*forbids restrictions targeting specific persons or organizations', r'MIT-style permissive terms for everyone except Anthropic, PBC')


if __name__ == '__main__':
    run_cli(CLAIM, check)
