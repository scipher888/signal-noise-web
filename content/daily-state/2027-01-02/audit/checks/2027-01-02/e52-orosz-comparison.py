import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e52-orosz-comparison', 'artifact': 'episode', 'type': 'attribution', 'story': 'Closed AI harnesses', 'quote': 'Gergely Orosz argued closed harnesses fail the trust test compared to open-source Codex CLI, OpenCode, T3Code, and Pi'}


def check(ctx):
    return ctx.require('gergelyorosz', r'@GergelyOrosz: Closed source AI harness apps', r'Trust me bro.*clearly doesn.t work', r'Codex CLI is trustworthy exactly because it.s open source', r'OpenCode, T3Code, Pi and others gaining rapid popularity also because of this')


if __name__ == '__main__':
    run_cli(CLAIM, check)
