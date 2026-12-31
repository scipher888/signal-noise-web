import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e77-sift-subprocessor', 'artifact': 'episode', 'type': 'attribution', 'story': 'Claude telemetry', 'quote': 'Sift Science is listed on its public Subprocessor List for fraud detection'}


def check(ctx):
    return ctx.require('anthropic2', r'Anthropic lists Sift on its public Subprocessor List for .Fraud and abuse detection', note='Reported by the repository author; the list itself is not supplied.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
