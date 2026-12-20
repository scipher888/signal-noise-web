import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'ot1-author-published', 'artifact': 'takeaways', 'type': 'objection', 'story': 'MITNC license', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'Author-published source-available license repository')
    if not ctx.art_has(r'(?:author|maintainer|developer)[- ]published|(?:maintainers|developers) (?:published|released|launched) (?:the |a )?(?:repository|license)'):
        return ctx.fail('framing', q, 'Identify the repository as author-published.')
    return ctx.ok('framing', q)


if __name__ == '__main__':
    run_cli(CLAIM, check)
