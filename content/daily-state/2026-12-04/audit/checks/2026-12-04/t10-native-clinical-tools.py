import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't10-native-clinical-tools', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'MedGemma 2', 'quote': 'native SQL, FHIR, and sandboxed clinical calculation tools'}


def check(ctx):
    q = ctx.find('medgemma', r'MedGemma 2 can write Python code that developers can run in a sandbox')
    return ctx.fail('medgemma', q, 'Tool calling is native; the model generates queries and code, while external application infrastructure executes them.') if q else ctx.need('medgemma', None, 'Verify whether execution is included or supplied by the developer.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
