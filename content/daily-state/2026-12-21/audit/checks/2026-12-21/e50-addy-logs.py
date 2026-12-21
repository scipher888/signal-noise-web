import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e50-addy-logs', 'artifact': 'episode', 'type': 'attribution', 'story': 'DeClaude backlash', 'quote': 'developer AddyFlux shared self-reported local logs alleging a recent Claude Code update slashed Opus five point five effort values and boosted tool-call chatter two hundred forty-nine percent while cutting reasoning share'}


def check(ctx):
    q = ctx.find('addysein2441', r'Then on Dec 15, you pushed a silent server-side prompt shift')
    return ctx.fail('addysein2441', q, 'The post attributes chatter and reasoning changes to a separate server-side shift, not the Claude Code effort update. It reports findings from logs, not necessarily publication of the logs.') if q else ctx.need('addysein2441', None, 'Check the distinct events and the evidence shared.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
