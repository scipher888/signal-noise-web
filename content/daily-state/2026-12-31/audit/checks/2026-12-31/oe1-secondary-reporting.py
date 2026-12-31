import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe1-secondary-reporting', 'artifact': 'episode', 'type': 'objection', 'story': 'Grok distillation', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'Secondary reporting \(Electrek summarizing The New York Times\)')
    r = r'(?:Electrek.{0,80}(?:summari[sz]|cover|cit|via|report).{0,45}(?:New York Times|NYT)|(?:New York Times|NYT).{0,90}(?:covered|summari[sz]ed|reported) by Electrek)'
    return ctx.ok('framing', q) if ctx.art_has(r) else ctx.fail('framing', q, 'Identify Electrek as secondary to the Times.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
