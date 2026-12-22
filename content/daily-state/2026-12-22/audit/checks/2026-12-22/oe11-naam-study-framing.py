import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe11-naam-study-framing', 'artifact': 'episode', 'type': 'objection', 'story': 'Claude Constitution', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'Independent Substack analysis summarizing Peter Kirgis and Tim Hua.s 1,001-edit self-alignment experiment across 10 models')
    p = r'Naam.{0,120}(?:analysis|interpretation|summary).{0,150}Kirgis.{0,30}Hua|Naam.s (?:independent|Substack) analysis'
    return ctx.ok('framing', q) if ctx.art_has(p) else ctx.fail('framing', q, 'Distinguish Naam’s analysis from the underlying Kirgis and Hua experiment.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
