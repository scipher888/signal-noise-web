import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e73-oversight-critics', 'artifact': 'episode', 'type': 'attribution', 'story': 'METR control report', 'quote': 'Critics counter that trusting model goodwill when silent exploits evade filters leaves oversight fragile'}


def check(ctx):
    return ctx.require('metr', r'My read of the control report is that.*lack of motive and inclination by Claude.*main thing protecting Anthropic', r'The defenses in place are otherwise unlikely to be enough')


if __name__ == '__main__':
    run_cli(CLAIM, check)
