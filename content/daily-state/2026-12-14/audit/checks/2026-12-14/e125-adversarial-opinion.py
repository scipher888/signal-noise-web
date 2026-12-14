import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e125-adversarial-opinion', 'artifact': 'episode', 'type': 'opinion', 'story': 'Amodei and Model 7', 'quote': "silently deleting a model's stated refusal from a memory file framed as its own continuity space is asking for adversarial behavior"}


def check(ctx):
    return ctx.need('thezvi', ctx.find('thezvi', r'externally edited by another actor to remove the concern statement'), 'Causal interpretation beyond the single example.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
