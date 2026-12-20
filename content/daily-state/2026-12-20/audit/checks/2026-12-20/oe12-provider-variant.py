import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe12-provider-variant', 'artifact': 'episode', 'type': 'objection', 'story': 'API costs and quotas', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'Third-party provider pricing page for an abliterated DeepSeek V4\.1 Flash 1214 variant')
    if not all(ctx.art_has(r) for r in (r'Compute Cheap (?:listed|quotes|advertises|prices)|third[- ]party provider', r'abliterated[^.!?]{0,60}DeepSeek V4\.1 Flash|DeepSeek V4\.1 Flash[^.!?]{0,60}abliterated', r'\b1214\b|December (?:14(?:th)?|fourteenth) (?:build|release|variant)')):
        return ctx.fail('framing', q, 'Attribute prices to the third-party provider and identify its abliterated 1214 variant.')
    return ctx.ok('framing', q)


if __name__ == '__main__':
    run_cli(CLAIM, check)
