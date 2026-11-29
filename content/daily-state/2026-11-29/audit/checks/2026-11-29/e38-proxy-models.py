import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e38-proxy-models', 'artifact': 'episode', 'type': 'qualifier', 'story': 'AISI monitor study', 'quote': 'optimizing only against separate proxy monitors including Qwen 3.8 27B and GPT-5.6 Luna'}


def check(ctx):
    q = ctx.find('uk2', r'only developed our attacks using feedback from a separate monitor model')
    if not q: return ctx.need('uk2', None, 'Check the proxy-only restriction.')
    return ctx.require('framing', r'Secondary coverage detailing proxy-monitor models \(Qwen 3\.8 27B, GPT-5\.6 Luna\b', note=q)


if __name__ == '__main__':
    run_cli(CLAIM, check)
