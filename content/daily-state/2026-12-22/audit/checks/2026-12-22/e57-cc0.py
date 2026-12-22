import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e57-cc0', 'artifact': 'episode', 'type': 'attribution', 'story': 'Claude Constitution', 'quote': "Anthropic released version two of Claude's Constitution under a public-domain license"}


def check(ctx):
    return ctx.require('anthropic2222', r'publishing an updated version of Claude.s constitution', r'The new version \(v2\)', r'publish Claude.s constitution under a Creative Commons CC0 1\.0 license')


if __name__ == '__main__':
    run_cli(CLAIM, check)
