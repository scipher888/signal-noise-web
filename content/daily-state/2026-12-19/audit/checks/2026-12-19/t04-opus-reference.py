import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't04-opus-reference', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'Anthropic pretraining restrictions', 'quote': 'near Opus 5.5'}


def check(ctx):
    q = ctx.find('anthropic', r'Both measures are designed to keep these models from advancing substantially beyond the capabilities of Claude Opus 5\.5 in this area')
    if not q:
        return ctx.need('anthropic', None, 'No matching Opus reference.')
    if ctx.art_has(r'already limits public gains near Opus 5\.5'):
        return ctx.fail('anthropic', q, 'The source describes a goal for targeted capabilities, not demonstrated proximity.')
    return ctx.need('anthropic', q, 'The fragment alone does not distinguish a goal from an observed result.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
