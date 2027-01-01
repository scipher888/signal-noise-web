import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e160-skepticism-earned', 'artifact': 'episode', 'type': 'opinion', 'story': 'Grok five', 'quote': "Nathan Lambert's skepticism well earned until open API access arrives"}


def check(ctx):
    return ctx.need('natolambert', ctx.find('natolambert', r'benchmarks are a bit weird'), 'Whether skepticism is well earned is editorial judgment.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
