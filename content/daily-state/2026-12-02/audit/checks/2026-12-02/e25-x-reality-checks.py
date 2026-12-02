import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e25-x-reality-checks', 'artifact': 'episode', 'type': 'attribution', 'story': 'PocketRL', 'quote': 'Critics on X quickly added two reality checks'}


def check(ctx):
    q = ctx.find('singularityhack', r'@Einkaufskorbens.*finetune a pretrained 7b model')
    r = ctx.find('singularityhack', r'@MathmoKiwi.*buy an RTX 5090 for \$4\.71')
    return ctx.need('singularityhack', q or r, 'The replies contain both objections, but the snapshot does not provide timestamps to verify “quickly.”')


if __name__ == '__main__':
    run_cli(CLAIM, check)
