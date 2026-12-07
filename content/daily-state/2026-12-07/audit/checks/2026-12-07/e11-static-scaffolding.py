import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e11-static-scaffolding', 'artifact': 'episode', 'type': 'attribution', 'story': 'Freehand', 'quote': 'Codex, Claude Code, and Gemini CLI load up to fifteen thousand tokens of behavioral rules, preset tools, fixed timeouts, and automatic memory compaction before a task begins.'}


def check(ctx):
    q = ctx.find('freehand', r'static prefix sums default instructions and enabled built-in tool schemas')
    if q:
        return ctx.fail('freehand', q, 'The token count measures instructions and schemas, not all listed runtime mechanisms.')
    return ctx.need('freehand', None, 'Verify what is counted in the static prefix.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
