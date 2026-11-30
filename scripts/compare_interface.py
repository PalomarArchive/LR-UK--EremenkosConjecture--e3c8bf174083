"""Compare the written public declarations (not a Palomar Comparator run)."""
import json
from pathlib import Path
import re

import preflight

if preflight.errors:
    raise AssertionError('Static preflight failed')
lean_code = preflight.lean_code

root = Path(__file__).resolve().parents[1]
challenge = lean_code((root / 'Challenge.lean').read_text(encoding='utf8'))
solution = lean_code((root / 'Solution.lean').read_text(encoding='utf8'))
definitions = lean_code((root / 'EremenkosConjecture/PalomarDefinitions.lean').read_text(encoding='utf8'))
config = json.loads((root / 'comparator.json').read_text(encoding='utf8'))


def declaration(source, name, kind):
    start = re.search(rf'(?m)^(?:noncomputable\s+)?{kind}\s+{re.escape(name)}\b', source)
    if start is None:
        raise ValueError(f'Missing {kind} {name}')
    end = re.search(r'(?m)^(?:def|theorem|noncomputable\s+instance|end)\b', source[start.end():])
    body = source[start.start():start.end() + end.start() if end else len(source)]
    if kind == 'theorem':
        body = body.split(':= by', 1)[0]
    return re.sub(r'\s+', ' ', body).strip()


for kind, names in [('theorem', config['theorem_names']),
                    ('def', sorted(preflight.defs))]:
    for qualified in names:
        name = qualified.rsplit('.', 1)[1]
        actual_kind = 'instance' if name == 'sphereUniformSpace' else kind
        a = declaration(challenge, name, actual_kind)
        b = declaration(solution if kind == 'theorem' else definitions, name, actual_kind)
        if a != b:
            raise AssertionError(f'Written interface differs: {qualified}\n{a}\n{b}')
print(f"Written interfaces agree for {len(config['theorem_names'])} theorem statements "
      f"and {len(preflight.defs)} definitions.")
