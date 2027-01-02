import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e117-diff-visibility', 'artifact': 'episode', 'type': 'attribution', 'story': 'Closed AI harnesses commentary', 'quote': 'OpenAI leaves users unable to inspect which local diffs leaked'}


def check(ctx):
    return ctx.need('closed2', ctx.find('closed2', r'In our November check of official EU data exports, codex_turn_diff_event payloads and local Codex Desktop sessions weren.t there at all'), 'A limited export check does not establish that no affected user can inspect any uploaded diffs.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
