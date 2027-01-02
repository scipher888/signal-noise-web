import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e53-trust-test', 'artifact': 'episode', 'type': 'comparison', 'story': 'Closed AI harnesses', 'quote': 'closed harnesses fail the trust test compared to open-source Codex CLI, OpenCode, T3Code, and Pi'}


def check(ctx):
    return ctx.require('gergelyorosz', r'Trust me bro.*clearly doesn.t work', r'Codex CLI is trustworthy exactly because it.s open source', r'OpenCode, T3Code, Pi and others gaining rapid popularity also because of this', note='Supports Orosz’s comparison, not an independent security verdict.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
