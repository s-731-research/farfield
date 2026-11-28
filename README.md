# farfield

Small helpers for estimating long-range wireless power links: how much power
survives a given distance, where the rest goes, and what that means at the
receiving end.

The maths is in [`docs/farfield-notes.pdf`](docs/farfield-notes.pdf). The code
mostly exists so I stop doing it on napkins.

```
pip install -e .
python -m farfield 1000        # compare leak rates over a 1000 km link
python examples/sweep.py       # leak rate around the optimal frequency
python -m pytest               # closed forms vs numerical integration
```

## What's in it

| module | what |
|---|---|
| `farfield.link` | spreading, beams, guided-mode decay, losses, stored energy |
| `farfield.tuning` | leak rate vs frequency, optimal frequency |
| `farfield.receiver` | charging a receiver with a leak |

Everything is plain Python and SI units. No dependencies.

## Status

Notes, not a paper. Some of this is wrong.

Unmaintained.
