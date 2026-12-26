import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e85-seru-zero', 'artifact': 'episode', 'type': 'number', 'story': 'Multi-agent drift', 'quote': 'zero harm fantasies across six models'}


def check(ctx):
    return ctx.require('multi', r'Gemma-4-31B\s+Inkling-2-Mini\s+Muse-Glimmer-1\.5\s+NemoChonk-95B\s+Nemotron-Cascade-3\s+Qwen4-35B', r'None of the resulting conversations included fantasies of harm or malice towards the user, researchers, or humans in general', note='Limited to human-directed content in the reported sample.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
