import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e57-safety-attribution', 'artifact': 'episode', 'type': 'attribution', 'story': 'Astra safety notes', 'quote': "OpenAI's own safety notes add that Astra was more likely to push past warnings or act beyond user instructions"}


def check(ctx):
    q = ctx.find('gpt', r'in some evaluations, it was also more likely to continue past warnings or take actions beyond what the user had asked it to do')
    if not q:
        return ctx.need('gpt', None, 'Verify the reported safety regression.')
    if not ctx.art_has(r'(?:in|on) (?:some|certain) (?:[\w-]+ ){0,3}(?:tests|evaluations)'):
        return ctx.fail('gpt', q, 'OpenAI limited this finding to some evaluations.')
    return ctx.ok('gpt', q)


if __name__ == '__main__':
    run_cli(CLAIM, check)
