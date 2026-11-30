import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't13-replaces-compaction', 'artifact': 'takeaways', 'type': 'attribution', 'story': 'Selune', 'quote': 'Selune v0.2.0 replaces chat compaction with SSD-authoritative memory, RAM-disk snapshots, and signed freshness leases'}


def check(ctx):
    s = ctx.find('iohk_charles', r'Every compaction and every restart wipes the rules')
    if s and ctx.absent('selune', r'(?:replaces|eliminates) (?:chat |context )?compaction') and ctx.absent('iohk_charles', r'(?:replaces|eliminates) (?:chat |context )?compaction'): return ctx.fail('iohk_charles', s, 'Durable recall addresses loss after compaction; eliminating compaction is not claimed.')
    return ctx.require('selune', r'Selûne v0\.2\.0', r'(?:replaces|eliminates) (?:chat |context )?compaction', r'authoritative SQLite database.*on SSD', r'read-only 0444 snapshots into tmpfs', r'issuing HMAC-SHA-256 freshness leases')


if __name__ == '__main__':
    run_cli(CLAIM, check)
