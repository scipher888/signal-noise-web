import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e111-real-danger', 'artifact': 'episode', 'type': 'opinion', 'story': 'DeepMind intrusion', 'quote': 'Miles Brundage and Zvi Mowshowitz put their fingers on the real danger'}


def check(ctx):
    return ctx.need('thezvi', ctx.find('thezvi', r'I would love a statement saying they definitely did not steal the model weights'), 'Editorial judgment about the principal risk.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
