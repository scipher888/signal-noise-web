import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e41-default-output-saving', 'artifact': 'episode', 'type': 'comparison', 'story': 'Gemini Helium', 'quote': "default high matches Hydrogen's top score using over forty percent fewer output tokens"}


def check(ctx):
    q = ctx.find('gemini', r'At its default thinking setting, it matches Hydrogen.s top intelligence score while using over 40% fewer output tokens')
    if not q:
        return ctx.need('gemini', None, 'No matching default-setting comparison.')
    return ctx.require('artificialanlys', r'At its default high effort, Helium scores 50, matching Hydrogen \(xhigh, 50\)', note=q)


if __name__ == '__main__':
    run_cli(CLAIM, check)
