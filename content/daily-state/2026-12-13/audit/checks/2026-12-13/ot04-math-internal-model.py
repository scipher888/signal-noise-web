import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'ot04-math-internal-model', 'artifact': 'takeaways', 'type': 'objection', 'story': 'OpenAI math manuscripts', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'unnamed internal OpenAI model')
    if not ctx.art_has(r'(?:unnamed|undisclosed|unreleased) internal (?:OpenAI )?model'):
        return ctx.fail('framing', q, 'Identify the model as internal and not publicly identified or released.')
    return ctx.ok('framing', q)


if __name__ == '__main__':
    run_cli(CLAIM, check)
