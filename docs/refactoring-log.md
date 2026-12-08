# Refactoring Log

| PR | Branch | Smell | Technique |
|----|--------|-------|-----------|
| #1 | refactor/extract-constants | Magic numbers (12.0, 9.0, 24.0) | Replace Magic Number with Symbolic Constant |
| #2 | refactor/rename-and-cleanup | Unclear names, needless list in min() | Rename Variable/Method, Simplify Expression |
| #3 | fix/parrot-indentation | Indentation regression after rename | Fix |
| #4 | refactor/factory-method | Callers construct Parrot directly | Introduce Factory Method |
| #5 | refactor/polymorphism | Type-code conditionals in speed() and cry() | Replace Type Code with Subclasses, Replace Conditional with Polymorphism |
| #6 | refactor/push-down-fields | Fields used by one type only | Push Down Field |