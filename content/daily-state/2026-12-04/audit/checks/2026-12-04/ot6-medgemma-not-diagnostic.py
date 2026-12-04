import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'ot6-medgemma-not-diagnostic', 'artifact': 'takeaways', 'type': 'objection', 'story': 'MedGemma 2', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'explicit non-clinical-diagnostic disclaimers')
    return ctx.ok('framing', q) if ctx.art_has(r'not (?:intended|for|validated|approved|to be used)[^.?!]{0,110}(?:diagnos|direct clinical use|treatment decisions)|non[- ]clinical[- ]diagnostic|(?:must not|should not)[^.?!]{0,100}(?:diagnos|directly inform treatment)') else ctx.fail('framing', q, 'Carry the disclaimer against using model outputs for direct clinical diagnosis or treatment decisions.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
