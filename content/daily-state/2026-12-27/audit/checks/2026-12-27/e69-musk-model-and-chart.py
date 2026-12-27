import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e69-musk-model-and-chart', 'artifact': 'episode', 'type': 'attribution', 'story': 'Grok claims', 'quote': "Elon Musk's claim that Grok four point eight became a one point eight trillion parameter looped model scoring fifty-six point eight on an Artificial Analysis Intelligence Index chart"}


def check(ctx):
    return ctx.require('spacex', r'Elon Musk says Grok 4\.8 will now be a 1\.8 trillion parameter looped model, and a chart he posted reportedly scores it 56\.8 on the Artificial Analysis Intelligence Index')


if __name__ == '__main__':
    run_cli(CLAIM, check)
