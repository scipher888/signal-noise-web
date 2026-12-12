import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'ot5-metr-generalization', 'artifact': 'takeaways', 'type': 'objection', 'story': 'METR case studies', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'explicit generalization caveats')
    p = r'(?:may not|does not|do not|might not|unclear (?:whether|how)|cannot)[^.!?]{0,90}generali[sz]|(?:limited|uncertain) generalizability|not evidence[^.!?]{0,80}real[- ]world'
    return ctx.ok('framing', q) if ctx.art_has(p) else ctx.fail('framing', q, 'State explicitly that generalization beyond the toy settings is uncertain.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
