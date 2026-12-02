import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't19-critic-attribution', 'artifact': 'takeaways', 'type': 'attribution', 'story': 'PocketRL', 'quote': 'critics note it fine-tunes an existing pretrained model rather than training from scratch'}


def check(ctx):
    return ctx.require('singularityhack', r'@Einkaufskorbens.*finetune a pretrained 7b model', note='An X critic explicitly makes this distinction; the snapshot does not establish broad agreement.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
