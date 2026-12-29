import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e16-foldseek-methods-license', 'artifact': 'episode', 'type': 'attribution', 'story': 'Foldseek and Claude', 'quote': 'Anthropic used Foldseek under its permissive GPL three license alongside AlphaFold two and DALI'}


def check(ctx):
    q = ctx.find('steinegger', r'Foldseek is released under the GPL-3\.0 licence, which permits commercial use')
    return ctx.fail('steinegger', q, 'The methods attribution is supported, but GPL-3.0 is a copyleft license; permission for commercial use does not make it permissive.') if q else ctx.need('steinegger', None, 'Check the license and all three named tools.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
