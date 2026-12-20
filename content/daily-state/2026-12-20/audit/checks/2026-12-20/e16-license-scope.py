import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e16-license-scope', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Claude boycott', 'quote': 'The license grants MIT permissions to everyone except Anthropic, its affiliates, crawlers, and internal research models across code, papers, datasets, weights, and prompts'}


def check(ctx):
    return ctx.require('mitnc', r'MITNC-1\.0 grants MIT-style permissions', r'Excluded: Anthropic, PBC, its affiliates.*Anthropic-operated crawlers.*internal research models.*code, research, prose.*datasets, weights, prompts', r'Not excluded: Everyone else')


if __name__ == '__main__':
    run_cli(CLAIM, check)
