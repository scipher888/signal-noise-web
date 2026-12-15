import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'ot6-silent-custom-runtime', 'artifact': 'takeaways', 'type': 'objection', 'story': 'Silent Earth benchmark', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'in a custom runtime')
    return ctx.ok('framing', q) if ctx.art_has(r'(?:custom runtime|one sensor-oriented runtime|single (?:Octopus OS )?runtime|Octopus OS.s (?:custom|sensor-oriented) runtime)') else ctx.fail('framing', q, 'Disclose that the benchmark ran in one custom runtime; naming Octopus OS alone does not state the limitation.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
