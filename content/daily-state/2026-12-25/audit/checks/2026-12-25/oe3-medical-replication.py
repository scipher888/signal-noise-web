import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe3-medical-replication', 'artifact': 'episode', 'type': 'objection', 'story': 'DeepMind medical preprint', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'not independent peer-reviewed replication')
    return ctx.ok('framing', q) if ctx.art_has(r'not (?:an? )?independent(?:ly)? (?:peer[- ]reviewed|replicat\w+|verif\w+)|no independent (?:peer[- ]review|replication|verification)|not (?:yet )?peer[- ]reviewed') else ctx.fail('framing', q, 'Make clear that this is not independent peer-reviewed replication.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
