import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't08-offline-live-comparison', 'artifact': 'takeaways', 'type': 'comparison', 'story': 'Claude Desktop device check', 'quote': 'could run 153 Windows queries across 136 fields, though LiteLoaderCC noted its live capture saw 26 checks'}


def check(ctx):
    return ctx.require('claude', r'LiteLoaderCC.*published a long report', r'The developers ran the code offline on a Windows PC', r'It made 153 queries and produced a report with 136 fields', r'In the one live session that the developers recorded, Anthropic.s server asked for 26 checks')


if __name__ == '__main__':
    run_cli(CLAIM, check)
