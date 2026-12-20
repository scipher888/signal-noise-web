import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e99-composability', 'artifact': 'episode', 'type': 'opinion', 'story': 'Claude boycott', 'quote': 'naming one excluded company breaks the composability norm that made permissive licenses work'}


def check(ctx):
    return ctx.need('mitnc', ctx.find('mitnc', r'Open Source Definition forbids restrictions targeting specific persons or organizations'), 'The licensing note does not settle the broader claim about composability.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
