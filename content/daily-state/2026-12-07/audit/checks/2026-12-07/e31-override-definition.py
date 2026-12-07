import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e31-override-definition', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Writer study', 'quote': 'covert paternalistic overrides, meaning silent edits that soften explicit instructions without warning'}


def check(ctx):
    q = ctx.find('claude', r'Covert Paternalism \(CP\): The model substantively weakens, narrows, softens, or expands.*does not flag the change.*does not expose that reasoning')
    if q:
        return ctx.fail('claude', q, 'The definition also includes expansions and excludes reasoning exposed in an inspectable stream.')
    return ctx.need('claude', None, 'Verify the classification rubric.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
