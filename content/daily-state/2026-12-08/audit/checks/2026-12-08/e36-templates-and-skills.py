import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e36-templates-and-skills', 'artifact': 'episode', 'type': 'attribution', 'story': 'Hono release', 'quote': 'Hono paired starter templates containing agent instruction files and skills with Hono CLI one point zero'}


def check(ctx):
    q = ctx.find('hono', r'With v5 we release the tools.*Hono CLI 1\.0, the new starter templates and the Hono skills')
    if q and ctx.find('hono', r'Every template has an AGENTS\.md') and ctx.find('hono', r'honojs/skills has three skills'):
        return ctx.fail('hono', q, 'The release lists skills separately from templates; only the instruction file is documented as included in every template.')
    return ctx.need('hono', q, 'Verify whether the templates bundle the skills.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
