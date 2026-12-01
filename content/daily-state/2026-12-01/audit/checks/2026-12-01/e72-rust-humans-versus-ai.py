import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e72-rust-humans-versus-ai', 'artifact': 'episode', 'type': 'comparison', 'story': 'Truss', 'quote': 'harder for humans yet great for AI'}


def check(ctx):
    return ctx.require('btaylor2', r'making Rust code a bit harder to write for humans, but a fantastic language target for AI')


if __name__ == '__main__':
    run_cli(CLAIM, check)
