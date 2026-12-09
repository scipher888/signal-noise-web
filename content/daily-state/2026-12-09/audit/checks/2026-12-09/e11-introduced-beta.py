import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e11-introduced-beta', 'artifact': 'episode', 'type': 'attribution', 'story': 'Anthropic Authorization', 'quote': 'Anthropic introduced beta support for Workload Authorization Grants'}


def check(ctx):
    return ctx.require('anthropic', r'Today we.re introducing support for Workload Authorization Grant \(WAG\)', r'WAG is co-authored by Anthropic and is supported in Claude Tag and Claude Managed Agents in beta')


if __name__ == '__main__':
    run_cli(CLAIM, check)
